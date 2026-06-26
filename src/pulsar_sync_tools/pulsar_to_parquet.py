# coding utf-8
import time
import pandas as pd
import numpy as np
import json
from impala.dbapi import connect
from hdfs.client import Client
from tempfile import NamedTemporaryFile
import datetime
import threading, traceback
from pulsar_sync_tools.pulsar_consumer_common import PulsarConsumer
from io import StringIO
import socket
from common import glovar


def timestamp_default_mapper(ts):
    if isinstance(ts, str):
        return ts
    elif isinstance(ts, int):
        ts_str = str(ts)
        suffix_len = 19 - len(ts_str)
        ns_ts_str = ts_str + ''.join(['0' for i in range(0, suffix_len)])
        return int(ns_ts_str)


DEFAULT_HDFS_NAMENODE_HTTP_PORT = 9870

TYPE_DICT = {
    'float': lambda x: float(x) if x is not None else 0.0,
    'double': lambda x: float(x) if x is not None else 0.0,
    'bigint': lambda x: int(x) if x is not None else 0,
    'int': lambda x: int(x) if x is not None else 0,
    'string': lambda x: str(x) if x is not None else '',
    'boolean': lambda x: bool(x) if x is not None else False,
    'timestamp': timestamp_default_mapper
}

NPTYPE = {
    'float': np.float32,
    'double': np.float64,
    'bigint': np.int64,
    'int': np.int32,
    'string': np.str,
    'boolean': np.bool,
    'timestamp': np.datetime64}


class PulsarToParquet(PulsarConsumer):

    def __init__(self, conf, logger, dat_logger, thread_num, *args, **kwargs):
        super(PulsarToParquet, self).__init__(conf, logger, dat_logger, thread_num, *args, **kwargs)
        self.dtype = None
        self.columns = None
        self.hive_table_path = conf.get("hive_table_path")
        self.target_table = conf.get("parquet_table_name")
        self.data_base = str(conf.get("parquet_table_name")).strip().split('.')[0]
        self.parquet_table_name = str(conf.get("parquet_table_name")).strip().split('.')[1]
        self.impala_host = conf.get("impala_host")
        self.hdfs_host = conf.get("hdfs_host")
        self.hdfs_port = conf.get("hdfs_port")
        self.partition_set = set()
        self.active_hdfs_ip = ''
        self.choose_active_hdfs_node()
        self.get_days_partitions()
        self.get_schemas()

    def telnet_port(self, server_ip, port):
        sk = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sk.settimeout(1)  # 设置超时时间
        res = False
        try:
            sk.connect((server_ip, port))
            res = True
        except Exception:
            self.logger.info(f"check ip port {server_ip} failed")
        sk.close()
        return res

    # 在配置的hdfs_ip列表里面，选择活动的ip,并返回hdfs client的url
    # 如果没有一个可用的，则无线循环等待新的可用节点出现
    def choose_active_hdfs_node(self):
        active_ip = []
        # self.active_hdfs_ip = ''
        hdfs_host = self.hdfs_host
        if hdfs_host is None or hdfs_host == '':
            raise Exception("hdfs port is empty")
        is_ok = True

        while is_ok:
            if not glovar.x:
                self.logger.info("kill signal, exit")
                is_ok = False

            for ip in hdfs_host.split(";"):
                if self.telnet_port(ip, DEFAULT_HDFS_NAMENODE_HTTP_PORT):
                    active_ip.append('http://' + ip + ':' + str(DEFAULT_HDFS_NAMENODE_HTTP_PORT))
                    is_ok = False
            if is_ok:
                self.logger.info(threading.current_thread().name + " waiting, get one active hdfs node, "
                                                                   "if not consumer, it is hanging in loop."
                                                                   "please check the hdfs port is opened. sleep 20s")
                # 每次循环一圈检测后，没有成功检测到则停留20S
                time.sleep(20)
        if not is_ok:
            self.active_hdfs_ip = ";".join(active_ip)
            self.logger.info(
                threading.current_thread().name + " get the right hdfs namenode ip " + self.active_hdfs_ip)
        else:
            self.logger.error(threading.current_thread().name + " get the right hdfs namenode ip failed")

    def get_days_partitions(self):
        try:
            with connect(self.impala_host) as conn:
                cur = conn.cursor()
                sql_im = f"show partitions {self.target_table}"
                cur.execute(sql_im)
                for one in cur:
                    self.partition_set.add(one[0])
            self.logger.info(threading.current_thread().name + str(self.partition_set))
        except Exception as e:
            self.logger.error(threading.current_thread().name + traceback.format_exc())
            self.logger.error(threading.current_thread().name + str(e))
            self.logger.error(threading.current_thread().name + " get partition fail")

    def get_schemas(self):
        with connect(self.impala_host) as conn:
            cur = conn.cursor()
            cur.execute(f"describe {self.target_table}")
            schema = cur.fetchall()
            # print(schema)
        impala_fields = schema
        dtype = dict([(f[0], NPTYPE[f[1]]) for f in impala_fields])
        self.dtype = dtype
        convert_dates = [k for k, v in dtype.items() if v == np.datetime64]
        self.columns = convert_dates

    def write_to_database(self, records_dict):
        for day, records in records_dict.items():
            # print("day is %d, len %d" % (day, len(records)))
            self.upload_and_refresh_parquet(day, records)

    def add_partition_day(self, day):
        if str(day) in self.partition_set:
            pass
        else:
            add_partition_sql = f'alter table {self.target_table} add if not exists   partition (day={day}) '
            with connect(self.impala_host) as conn:
                cur = conn.cursor()
                cur.execute(add_partition_sql)
            self.partition_set.add(str(day))

    def upload_and_refresh_parquet(self, day, records):
        today = datetime.date.today()
        yesterday = today - datetime.timedelta(days=1)
        yesterday = int(str(yesterday).replace('-', ''))
        if day < yesterday:
            self.logger.info(threading.current_thread().name +
                             "insert data day is less than yesterday, then drop it, data counts %d", len(records))
            return
        dfs = pd.read_json(StringIO(json.dumps(records)), orient='records', convert_dates=self.columns,
                           keep_default_dates=False, dtype=self.dtype)
        # parquet table not include the partition column
        del dfs['day']
        with NamedTemporaryFile(mode='w', encoding='utf8', suffix='.parquet') as tmp_file:
            dfs.to_parquet(tmp_file.name, compression='snappy')
            # table_path = "/user/hive/warehouse/buffer.db/trade_rate_parquet/day=20200418/"
            self.add_partition_day(day)
            table_path = f'{self.hive_table_path}/{self.data_base}.db/{self.parquet_table_name}/day={day}/'
            try:
                hdfs_client = Client(self.active_hdfs_ip)
                hdfs_client.upload(table_path, tmp_file.name)
            except Exception as e:
                self.logger.error(traceback.format_exc())
                self.logger.info(
                    threading.current_thread().name + " waiting, get one active hdfs node, if not consumer, "
                                                      "it is hanging in loop. please check the hdfs port is opened.")
                self.choose_active_hdfs_node()
                #  retry once after 5s
                time.sleep(5)
                hdfs_client = Client(self.active_hdfs_ip)
                hdfs_client.upload(table_path, tmp_file.name)
            # refresh metadata
            sql_im = f"refresh {self.target_table} partition(day={day})"
            try:
                with connect(self.impala_host) as conn:
                    cur = conn.cursor()
                    cur.execute(sql_im)
            except Exception as e:
                # self.logger.info(str(e))
                self.logger.error(traceback.format_exc())
                self.logger.error("refresh table error, but data is write into hdfs")
        self.logger.info(threading.current_thread().name + " inserted into parquet total count %d", len(dfs))
