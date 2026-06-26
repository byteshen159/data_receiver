# coding utf-8
from clickhouse_driver import Client
from pulsar_sync_tools.pulsar_consumer_common import PulsarConsumer
import threading


class PulsarToClickHouse(PulsarConsumer):

    def __init__(self, conf, logger, dat_logger, thread_num, *args, **kwargs):
        super(PulsarToClickHouse, self).__init__(conf, logger, dat_logger, thread_num, *args, **kwargs)
        self.clickhouse_host = conf.get('clickhouse_host')
        self.clickhouse_port = conf.get('clickhouse_port')
        self.clickhouse_alt_hosts = conf.get('clickhouse_alt_hosts')
        self.clickhouse_sql = conf.get('clickhouse_sql')

    def write_to_database(self, records_dict):
        data_list = []
        partition_num = 0
        for day, records in records_dict.items():
            partition_num += 1
            for one_data in records:
                data_list.append(one_data)
            if partition_num > 50:
                self.insert_into_clickhouse(data_list)
                data_list = []
                partition_num = 0
        if data_list and len(data_list) > 0:
            self.insert_into_clickhouse(data_list)

    def insert_into_clickhouse(self, data_list):
        if len(data_list) <= 0:
            return 0
        client = Client(host=self.clickhouse_host, port=int(self.clickhouse_port), alt_hosts=self.clickhouse_alt_hosts)
        rv1 = client.execute(self.clickhouse_sql, data_list)
        # client.disconnect()
        self.logger.info(threading.current_thread().name + 'sync to clickhouse : %d', rv1)
