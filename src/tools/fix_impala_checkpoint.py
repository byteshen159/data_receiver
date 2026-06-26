from datetime import datetime
import traceback
import json, requests
import pandas as pd
import numpy as np
import json
from impala.dbapi import connect
from hdfs.client import Client
from tempfile import NamedTemporaryFile
import threading, traceback
from io import StringIO
import os, time


def timestamp_default_mapper(ts):
    if isinstance(ts, str):
        return ts
    elif isinstance(ts, int):
        ts_str = str(ts)
        suffix_len = 19 - len(ts_str)
        ns_ts_str = ts_str + ''.join(['0' for i in range(0, suffix_len)])
        return int(ns_ts_str)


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


class PulsarToParquet:
    def __init__(self):
        self.dtype = None
        self.columns = None
        self.hive_table_path = "/user/hive/warehouse"
        self.target_table = "tmp.recommend_goods_trace_abtest_fix"
        self.data_base = "tmp"
        self.parquet_table_name = "recommend_goods_trace_abtest_fix"
        self.impala_host = "jstzjk-133176-prod-tb-bigdata-bigdata"
        self.hdfs_host = "zjk-bigdata002"
        self.hdfs_port = "9870"
        self.get_schemas()
        self.days = set()

    def get_schemas(self):
        with connect(self.impala_host) as conn:
            cur = conn.cursor()
            cur.execute(f"describe {self.target_table}")
            schema = cur.fetchall()
            print("类型 %s" % schema)
        impala_fields = schema
        dtype = dict([(f[0], NPTYPE[f[1]]) for f in impala_fields])
        # print("dtype: %s" % dtype)
        self.dtype = dtype
        convert_dates = [k for k, v in dtype.items() if v == np.datetime64]
        self.columns = convert_dates

    def add_partition_day(self, day):
        add_partition_sql = f'alter table {self.target_table} add if not exists   partition (day={day}) '
        with connect(self.impala_host) as conn:
            cur = conn.cursor()
            cur.execute(add_partition_sql)

    def refresh(self, day):
        sql_im = f"refresh {self.target_table}  partition(day={day})"
        print("sql语句sql_im: %s" % sql_im)
        with connect(self.impala_host) as conn:
            cur = conn.cursor()
            print("cur: %s" % sql_im)
            cur.execute(sql_im)

    def upload_and_refresh_parquet(self, day, records, ):
        records = list(filter(lambda x: x['day'] == day, records))
        dfs = pd.read_json(StringIO(json.dumps(records)), orient='records', convert_dates=self.columns,
                           keep_default_dates=False, dtype=self.dtype)
        # parquet table not include the partition column
        try:
            del dfs['day']
        except Exception as e:
            print(e)
            return
        with NamedTemporaryFile(mode='w', encoding='utf8', suffix='.parquet') as tmp_file:
            # print(tmp_file.name)
            dfs.to_parquet(tmp_file.name, compression='snappy')
            # table_path = "/user/hive/warehouse/buffer.db/trade_rate_parquet/day=20200418/"
            table_path = f'{self.hive_table_path}/{self.data_base}.db/{self.parquet_table_name}/day={day}/'
            print("table path is %s" % table_path)
            hdfs_client = Client(f"http://{self.hdfs_host}:{self.hdfs_port}")
            hdfs_client.upload(table_path, tmp_file.name)
            # refresh metadata


def parse(dic):
    # platform_tb = dic.get("platform", "")
    # print(platform_tb)

    order_id = dic.get("order_id", "")
    print("order_id:" + order_id)

    shop_id = dic.get("shop_id", "")
    print("shop_id:" + shop_id)

    buyer_id = dic.get("buyer_id", "")
    print("buyer_id:" + buyer_id)

    original_status = dic.get("status", "")
    print(original_status)

    plat_goods_ids = dic.get("item_ids", "")
    print(plat_goods_ids)

    # update_time_datetime = json.dumps((dic.get("updated_at", 0)),default=str)
    update_time_datetime = (datetime.fromtimestamp(dic.get("updated_at", 0)).strftime("%Y-%m-%d %H:%M:%S"))
    print("时间:" + update_time_datetime)

    res_dic = dict(
        platform="tb",
        order_id=order_id,
        shop_id=shop_id,
        buyer_id=buyer_id,
        payment=int(dic.get("payment", 0) * 100),
        status=original_status,
        # original_status=original_status,
        plat_goods_id=(plat_goods_ids),
        updated_at=(update_time_datetime),
        # plat_goods_id=list(plat_goods_ids_set),
        # day=int(update_time_datetime.strftime("%Y%m%d")),
        # day=int((datetime.fromtimestamp(dic.get("updated_at", 0))).strftime("%Y%m%d")),
        day=int(update_time_datetime[0:10].replace("-", "")),

    )
    return [res_dic]


def get_file_list_and_insert(cur_path, str1, day):
    PulsarToParquet().add_partition_day(day)
    if os.path.exists(cur_path):
        for dirpath, dirnames, filenames in os.walk(cur_path):
            for filepath in filenames:
                image_name = os.path.join(dirpath, filepath)
                match_obj = str1 in filepath
                if match_obj:
                    print('current file is %s' % image_name)
                    len_index = 0
                    tmp_list = []
                    with open(image_name, 'r') as f:
                        for line in f:
                            # print(line)
                            dict1 = json.loads(line)
                            len_index += 1
                            # 时间字符串需要格式化为datetime
                            tmp_list.append(dict1)
                            if len_index % 50000 == 0:
                                PulsarToParquet().upload_and_refresh_parquet(day, tmp_list)
                                tmp_list = []
                                time.sleep(2)
                    if len(tmp_list) > 0:
                        PulsarToParquet().upload_and_refresh_parquet(day, tmp_list)
                        tmp_list = []
    PulsarToParquet().refresh(day)


# 指定文件修复
def get_file_list_and_insert_one_file(cur_path, file_name, day):
    PulsarToParquet().add_partition_day(day)
    if os.path.exists(cur_path):
        for dirpath, dirnames, filenames in os.walk(cur_path):
            for filepath in filenames:
                image_name = os.path.join(dirpath, filepath)
                match_obj = file_name in filepath
                if match_obj:
                    print('current file is %s' % image_name)
                    len_index = 0
                    tmp_list = []
                    with open(image_name, 'r') as f:
                        for line in f:
                            # print(line)
                            dict1 = json.loads(line)
                            len_index += 1
                            # 时间字符串需要格式化为datetime
                            # time_str1 = dict1.get("time")
                            # dict1["time"] = datetime.strptime(time_str1, '%Y-%m-%d %H:%M:%S.%f')
                            tmp_list.append(dict1)
                            if len_index % 50000 == 0:
                                PulsarToParquet().upload_and_refresh_parquet(day, tmp_list)
                                tmp_list = []
                                time.sleep(2)
                    if len(tmp_list) > 0:
                        PulsarToParquet().upload_and_refresh_parquet(day, tmp_list)
                        tmp_list = []


if __name__ == '__main__':
    # checkpoint.log.2023-09-12.4
    day1 = 20231014
    str_day = (datetime.strptime(str(day1), '%Y%m%d')).strftime('%Y-%m-%d')
    path1 = '/data2/tmp/pulsar_receiver_data/data_dir/recommend_goods_trace_abtest/checkpoint'
    get_file_list_and_insert(path1, str_day, day1)
    # get_file_list_and_insert_one_file(path1, 'checkpoint.log.2023-09-12.4', 20230913)
    print('done')
