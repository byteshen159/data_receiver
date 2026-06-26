# -*- coding=utf-8 -*-
import json
import logging
from logging import handlers
import sys
from log_handler import ratation_log_v1
import threading, signal, os
from common import glovar


def read_config(conf_path):
    """"读取配置"""
    with open(conf_path) as json_file:
        config = json.load(json_file)
    return config


# for general log,这里是基础的日志方法带有时间
def init_logger(level, conf):
    base_path = conf.get("base_path", "")
    if not base_path:
        print('base_image path is not configured, please check your json configure file! exit!')
        sys.exit(-1)
    check_directory(base_path)
    log_dir = base_path + '/log'
    check_directory(log_dir)
    logger_class_name = conf.get("logger_class_name")
    if logger_class_name == "":
        print("logger name is empty")
        exit(-1)
    log_name = logger_class_name + '.log'
    logger = logging.getLogger(logger_class_name)
    logger.setLevel(level)
    debug_handler = handlers.TimedRotatingFileHandler(f'{log_dir}/{log_name}', when='D', encoding='utf-8')
    debug_handler.setLevel(logging.DEBUG)
    debug_handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
    logger.addHandler(debug_handler)
    return logger


# for data wal, WAL日志没有时间字段，按天和大小切换日志
def _init_wal_logger_(base_path):
    wal_logger = logging.getLogger("wal_logger")
    wal_dir = f"{base_path}/wal"
    if not os.path.isdir(wal_dir):
        os.mkdir(wal_dir)
    wal_handler = ratation_log_v1.WalRotatingFileHandler(
        filename=f"{wal_dir}/wal.log",
        when="D",
        encoding='utf-8'
    )
    # wal_handler.setFormatter("%(message)s")
    wal_logger.setLevel(logging.INFO)
    wal_handler.setLevel(logging.INFO)
    wal_handler.setFormatter(logging.Formatter("%(message)s"))
    wal_logger.addHandler(wal_handler)
    return wal_logger


# init general log method without time，这里是check_point日志和异常数据日志初始化方法
def init_logger_general_method(base_path, log_dir_name):
    general_logger = logging.getLogger(f"{log_dir_name}_logger")
    general_logger_dir = f"{base_path}/{log_dir_name}"
    check_directory(general_logger_dir)
    wal_handler = ratation_log_v1.WalRotatingFileHandler(
        filename=f"{general_logger_dir}/{log_dir_name}.log",
        when="D",
        encoding='utf-8'
    )
    # wal_handler.setFormatter("%(message)s")
    general_logger.setLevel(logging.INFO)
    wal_handler.setLevel(logging.INFO)
    wal_handler.setFormatter(logging.Formatter("%(message)s"))
    general_logger.addHandler(wal_handler)
    return general_logger


def check_directory(path):
    if not os.path.isdir(path):
        os.makedirs(path)


def multiple_thread_run(cfg, logger, data_logger, thread_num, **kwargs):
    table_type = cfg.get("table_type", "kudu")
    if table_type == "kudu":
        from pulsar_sync_tools import pulsar_to_kudu as pulsar_kudu
        logger.info(threading.current_thread().name + " kudu table")
        pc = pulsar_kudu.PulsarToKudu(cfg, logger, data_logger, thread_num, **kwargs)
        pc.run()
    elif table_type == "parquet":
        from pulsar_sync_tools import pulsar_to_parquet as pulsar_parquet
        logger.info(threading.current_thread().name + " parquet table")
        pc = pulsar_parquet.PulsarToParquet(cfg, logger, data_logger, thread_num, **kwargs)
        pc.run()
    elif table_type == "clickhouse":
        from pulsar_sync_tools import pulsar_to_clickhouse as pulsar_clickhouse
        logger.info(threading.current_thread().name + " clickhouse table")
        pc = pulsar_clickhouse.PulsarToClickHouse(cfg, logger, data_logger, thread_num, **kwargs)
        pc.run()
    elif table_type == "doris":
        from pulsar_sync_tools import pulsar_to_doris as pulsar_doris
        logger.info(threading.current_thread().name + " doris table")
        pc = pulsar_doris.PulsarToDoris(cfg, logger, data_logger, thread_num, **kwargs)
        pc.run()
    else:
        logger.info(threading.current_thread().name + " table type cannot recognized, exit")
        sys.exit(-1)


# 接收信号量，改变全局变量，来达到优雅退出的目的
def quit(signum, frame):
    running_logger.info('shut down all threads')
    # glovar.x is for exit gracefully
    glovar.x = False


if __name__ == '__main__':
    # 读取配置
    if len(sys.argv) != 2:
        raise RuntimeError("Error args!")
    # 开始捕获信号
    signal.signal(signal.SIGINT, quit)
    signal.signal(signal.SIGTERM, quit)
    cfg = read_config(sys.argv[1])
    global is_running
    running_logger = init_logger(logging.INFO, cfg)
    data_logger = init_logger_general_method(cfg.get("base_path"), 'wal')
    checkpoint_logger = init_logger_general_method(cfg.get("base_path"), 'checkpoint')
    bad_message_logger = init_logger_general_method(cfg.get("base_path"), 'bad_message')
    # 通过pulsar_host字段获取topic个数，用于决定开始几个线程订阅
    pulsar_host = cfg.get('pulsar_host', '')
    if not pulsar_host:
        print('pulsar_host is not set! exit! ')
        sys.exit(-1)
    pulsar_host = pulsar_host[:-1] if len(pulsar_host) > 1 and pulsar_host[-1] == ';' else pulsar_host
    thread_num = len(pulsar_host.split(';'))
    thread_list = []
    for x in range(0, thread_num):
        param1 = dict(
            cfg=cfg,
            data_logger=data_logger,
            logger=running_logger,
            thread_num=x,
            checkpoint_logger=checkpoint_logger,
            bad_message_logger=bad_message_logger
        )
        a = threading.Thread(target=multiple_thread_run, kwargs=param1)
        a.start()
        thread_list.append(a)

    # wait all sub thread exit
    [thread_list[x].join() for x in range(0, thread_num)]
    running_logger.info("main thread exit")
