# coding utf-8
import kudu
import traceback
import importlib
import threading
from pulsar_sync_tools.pulsar_consumer_common import PulsarConsumer


class PulsarToKudu(PulsarConsumer):
    def __init__(self, conf, logger, dat_logger,thread_num, *args, **kwargs):
        """
        conf:{pulsar_host, topic, subscription, ch_host, ch_port, }
        """
        super(PulsarToKudu, self).__init__(conf, logger, dat_logger, thread_num, *args, **kwargs)
        self.kudu_host = conf.get("kudu_host_master")
        self.kudu_port = int(conf.get("kudu_port", 7051))
        self.target_table = conf.get("kudu_table_name")

    
    # you need to handle the exception of kudu insert
    def write_to_database(self, records):
        # self.logger.info(threading.current_thread().name + "  out")
        # 连接到kudu主服务器
        index = 0
        table_name = self.target_table
        client = kudu.connect(self.kudu_host, self.kudu_port)
        # self.logger.info(threading.current_thread().name+"  pre insert to kudu")
        # 打开表
        table = client.table(table_name)
        client.table(table_name)
        session = client.new_session()
        for day, list_data in records.items():
            for one in list_data:
                # self.logger.info(record)
                index += 1
                op = table.new_upsert(one)
                session.apply(op)
        try:
            session.flush()
        except kudu.KuduBadStatus:
            self.logger.error(threading.current_thread().name+' '+session.get_pending_errors())
        finally:
            client.close()
            self.logger.info(threading.current_thread().name+" insert data into kudu master successfully, inserted data counts %d",
                             index)

