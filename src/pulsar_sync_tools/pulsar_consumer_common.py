# coding utf-8
import json
from abc import abstractmethod
from datetime import datetime
import pulsar
from pulsar import ConsumerType
# from pulsar import Timeout
import traceback
import importlib
import threading
from common import glovar
import time
from ratelimiter import RateLimiter
from pulsar_sync_tools import pressure_measure_tool as pmt


# 用于处理datetime类型的json序列化
class CJsonEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.strftime('%Y-%m-%d %H:%M:%S.%f')
        else:
            return json.JSONEncoder.default(self, obj)


class PulsarConsumer(object):
    def __init__(self, conf, logger, data_logger, thread_num, *args, **kwargs):
        """
        conf:{pulsar_host, topic, subscription, ch_host, ch_port, }
        """
        self.logger = logger
        self.conf = conf
        logger.info(threading.current_thread().name + ' init pulsarConsumer begin')
        logger.info('topic: ' + conf['topic'].split(';')[thread_num])
        logger.info('subscription: ' + conf['subscription'].split(';')[thread_num])
        self.base_path = self.conf["base_path"]
        self.client = pulsar.Client(conf['pulsar_host'].split(';')[thread_num])
        self.consumer = self.client.subscribe(conf['topic'].split(';')[thread_num],
                                              conf['subscription'].split(';')[thread_num], ConsumerType.Shared)
        logger.info(threading.current_thread().name + ' init PulsarConsumer success')
        self.insert_batch_num = int(conf.get("insert_batch_num", "50000"))
        self.parse_json = importlib.import_module(conf.get("raw_parser")).parse
        self.timeout_millis = int(conf.get("timeout_millis", "5000"))
        self.flush_interval = int(conf.get("flush_interval", "60"))
        self.original_data_logger = data_logger
        self.checkpoint_logger = kwargs.get("checkpoint_logger")
        self.bad_message_logger = kwargs.get("bad_message_logger")
        # self.rate_limiter = RateLimiter(max_calls=int(conf.get("max_calls", "5000")),
        #                                 period=int(conf.get("period", "2")), callback=self.limited)
        self.rate_limiter = RateLimiter(max_calls=int(conf.get("max_calls", "5000")),
                                        period=int(conf.get("period", "2")))
        logger.info('max_calls: ' + conf.get("max_calls", "50000"))
        logger.info('period: ' + conf.get("period", "2"))
        self.logger_class_name = conf.get("logger_class_name", "not_defined")
        self.need_wal = conf.get('need_wal', "True")
        self.buffer_wal = []
        self.default_wal_flush_count = 200

    # dump exception data to disk for recovery, not insert into database successfully
    def dump_exception_data_to_disk(self, data):
        self.logger.info(threading.current_thread().name + " dump_exception_data_to_disk ")
        for day, data_dict_list in data.items():
            self.checkpoint_logger.info("\n".join([json.dumps(x, cls=CJsonEncoder) for x in data_dict_list]))
            # for echo_row_json in data_dict:
            #     self.checkpoint_logger.info(json.dumps(echo_row_json))

    # dump original exception data to disk for recovery, which mean pulsar send error data
    def dump_original_error_data_to_disk(self, data):
        self.logger.info(threading.current_thread().name + " dump_original_error_data_to_disk ")
        self.bad_message_logger.info(json.dumps(data, cls=CJsonEncoder))

    # you need to implement this method
    @abstractmethod
    def write_to_database(self, records):
        pass

    def limited(self, until):
        duration = int(round(until - time.time()))
        self.logger.info('Rate limited, sleeping for {:d} seconds'.format(duration))

    # 将累计的wal数据dump到磁盘，内存中保存的是数组
    def flush_wal_log(self, need_flush_count):
        if len(self.buffer_wal) != 0 and len(self.buffer_wal) >= need_flush_count:
            self.original_data_logger.info("\n".join(self.buffer_wal))
            # self.original_data_logger.info(json.dumps(self.buffer_wal))
            # self.logger.info("flush %d rows", len(self.buffer_wal))
            self.buffer_wal = []

    # receive pulsar data and exchange json to what we need
    def recv_one_json(self):
        records = None
        try:
            msg = None
            i = None
            msg = self.consumer.receive(timeout_millis=self.timeout_millis)
            msg_str = msg.data().decode('utf8', errors='replace')
            is_test = pmt.Is_test_msg(msg)
            if self.need_wal == "True" and not is_test:
                self.buffer_wal.append(msg_str)
                self.flush_wal_log(self.default_wal_flush_count)
            self.consumer.acknowledge(msg)
            if is_test:
                return []
            i = json.loads(msg_str)
            # there send tow parameter : data and logger
            # records = self.parse_json(i)
            records = self.parse_json(i, self.logger)
        # except Timeout:
        # used for pulsar_client>=2.8
        #     # self.logger.info("time out")
        #     pass
        except Exception as load_exception:
            # 解析异常，数据刷到磁盘，然后确认消息。
            if msg:
                self.logger.error(load_exception)
                self.logger.error(traceback.format_exc())
                if i:
                    # 将解析错误数据刷到磁盘，重置开始时间和结束时间，重置records
                    # 这种是自己的parser 解析错误了。也保留在那里
                    # self.dump_exception_data_to_disk(i)
                    self.dump_original_error_data_to_disk("parse exception" + msg_str)
                    self.consumer.acknowledge(msg)
                    records = []
                else:
                    # 这里代表发送方的数据格式错误，不能解析为json
                    self.dump_original_error_data_to_disk(msg_str)
                    self.consumer.acknowledge(msg)
                    records = []
            else:
                # time out
                pass
        return records

    # running and insert data to database
    def run(self):
        start_time = end_time = datetime.now()
        wait_insert_list = dict()
        wait_insert_list_len = 0
        # is_running作为全局变量，是优雅退出的通知变量
        global is_running
        while glovar.x:
            records = self.recv_one_json()
            end_time = datetime.now()
            if records:
                with self.rate_limiter:
                    pass
                for res1 in records:
                    wait_insert_list_len += 1
                    day = res1.get("day")
                    if day in wait_insert_list:
                        wait_insert_list.get(day).append(res1)
                    else:
                        wait_insert_list[day] = [res1]
            cost_seconds = (end_time - start_time).seconds

            # 插入数据满足批次阈值，输入数据库
            if wait_insert_list_len >= self.insert_batch_num:
                try:
                    start_time = end_time = datetime.now()
                    # 这一轮的耗时置为0，防止后面超时的判断
                    cost_seconds = 0
                    self.write_to_database(wait_insert_list)
                    wait_insert_list = dict()
                    wait_insert_list_len = 0
                except Exception as e:
                    # 处理插入异常，如果异常则将数据dump到磁盘
                    self.logger.error("write to database exception")
                    self.logger.error(traceback.format_exc())
                    self.dump_exception_data_to_disk(wait_insert_list)
                    start_time = end_time = datetime.now()
                    wait_insert_list = dict()
                    wait_insert_list_len = 0
                    if self.need_wal == "True":
                        self.flush_wal_log(0)
            # 处理超时情况
            if cost_seconds >= self.flush_interval:
                if self.need_wal == "True":
                    self.flush_wal_log(0)
                start_time = end_time = datetime.now()
                if wait_insert_list_len > 0:
                    # 写入数据库
                    try:
                        self.write_to_database(wait_insert_list)
                        wait_insert_list = dict()
                        wait_insert_list_len = 0
                    except Exception as e:
                        # 处理插入异常，如果异常则将数据dump到磁盘
                        self.logger.error("write to database exception")
                        self.logger.error(traceback.format_exc())
                        self.dump_exception_data_to_disk(wait_insert_list)
                        start_time = end_time = datetime.now()
                        wait_insert_list = dict()
                        wait_insert_list_len = 0
                        if self.need_wal == "True":
                            self.flush_wal_log(0)
            # if wait_insert_list or len(wait_insert_list) > 0:
            #     try:
            #         if ((end_time - start_time).seconds >= self.flush_interval and wait_insert_list_len > 0) \
            #                 or wait_insert_list_len >= self.insert_batch_num:
            #             self.write_to_database(wait_insert_list)
            #             # 插入成功后，重置时间
            #             start_time = end_time = datetime.now()
            #             wait_insert_list = dict()
            #             wait_insert_list_len = 0
            #     except Exception as e:
            #         # 处理插入异常，如果异常则将数据dump到磁盘
            #         self.logger.info("write to database exception")
            #         self.logger.info(traceback.format_exc())
            #         self.dump_exception_data_to_disk(wait_insert_list)
            #         start_time = end_time = datetime.now()
            #         wait_insert_list = dict()
            #         wait_insert_list_len = 0
            #         if self.need_wal == "True":
            #             self.flush_wal_log(0)
        if len(wait_insert_list) > 0:
            try:
                self.write_to_database(wait_insert_list)
            except Exception as e:
                self.logger.error(traceback.format_exc())
                self.dump_exception_data_to_disk(wait_insert_list)
        if self.need_wal == "True":
            self.flush_wal_log(0)
        self.logger.info(threading.current_thread().name + " gracefully exit")
