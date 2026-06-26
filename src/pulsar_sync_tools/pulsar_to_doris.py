# coding utf-8
import time

from pulsar_sync_tools.pulsar_consumer_common import PulsarConsumer
import threading
import pymysql
import traceback
from DorisClient import DorisSession
from common import glovar


def _generate_sql(table, data, ):
    cols = ", ".join('`{}`'.format(k) for k in data.keys())
    val_cols = ', '.join('%s'.format(k) for k in data.keys())
    sql = """INSERT into %s (%s) VALUES (%s)""" % (table, cols, val_cols)
    return sql


class PulsarToDoris(PulsarConsumer):

    def __init__(self, conf, logger, dat_logger, thread_num, *args, **kwargs):
        super(PulsarToDoris, self).__init__(conf, logger, dat_logger, thread_num, *args, **kwargs)
        self.urls = str(conf.get('doris_url')).split(',')
        # self.active_host = str(self.urls[0].split(':')[0])
        # self.active_port = int(self.urls[0].split(':')[1])
        self.table = conf.get('doris_table')
        self.user = conf.get('doris_user')
        self.password = conf.get('doris_password')
        self.database = conf.get('doris_database')
        self.sql = None
        self.doris_cfg = {
            'fe_servers': self.urls,
            'database': self.table.split('.')[0],
            'user': self.user,
            'passwd': self.password,
        }
        self.res = []
        self.count = 0

    def write_to_database(self, records_dict):
        self.logger.info(f"prepare, count {self.count + 1}")
        for day, records in records_dict.items():
            if records is not None or len(records) > 0:
                self.res += records
        self.count += 1
        if self.res is None or len(self.res) == 0:
            return
        if len(self.res) >= 10000 or self.count >= 5 or not glovar.x:
            try:
                self.logger.info(threading.current_thread().name + ' prepare sync to doris : %d', len(self.res))
                doris = DorisSession(**self.doris_cfg)
                doris.streamload(self.table.split('.')[1], self.res)
                self.logger.info(threading.current_thread().name + ' sync to doris : %d', len(self.res))
            except Exception as e:
                self.logger.info(f"insert into doris Error: {e}")
                self.logger.info(traceback.format_exc())
                raise e
            finally:
                self.res = []
                self.count = 0
