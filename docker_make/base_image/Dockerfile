FROM registry.cn-zhangjiakou.aliyuncs.com/tempai/python:v3.6.8


RUN pip3 install Cython -i https://mirrors.aliyun.com/pypi/simple/ --default-timeout=100\
 && pip3 install pulsar_client==2.6.0 -i https://mirrors.aliyun.com/pypi/simple/ --default-timeout=100 \
 && pip3 install impyla==0.16.2 -i https://mirrors.aliyun.com/pypi/simple/ --default-timeout=100 \
 && pip3 install hdfs -i https://mirrors.aliyun.com/pypi/simple/ --default-timeout=100 \
 && pip3 install clickhouse_driver -i https://mirrors.aliyun.com/pypi/simple/ --default-timeout=100 \
 && pip3 install pandahouse==0.2.7 -i https://mirrors.aliyun.com/pypi/simple/ --default-timeout=100 \
 && pip3 install numpy==1.19.0 -i https://mirrors.aliyun.com/pypi/simple/ --default-timeout=100 \
 && pip3 install fastparquet==0.4.1 -i https://mirrors.aliyun.com/pypi/simple/ --default-timeout=100 \
 && pip3 install ratelimiter -i https://mirrors.aliyun.com/pypi/simple/ --default-timeout=100 \
 && pip3 install fsspec -i https://mirrors.aliyun.com/pypi/simple/ --default-timeout=100 \
 && pip3 install bson -i https://mirrors.aliyun.com/pypi/simple/ --default-timeout=100 \
 && pip3 install python-snappy -i https://mirrors.aliyun.com/pypi/simple/ --default-timeout=100 \
 && pip3 install pymongo -i https://mirrors.aliyun.com/pypi/simple/ --default-timeout=100 \
 && mkdir -p  /code_workplace/data_receiver && mkdir -p  /data2/tmp/pulsar_receiver_data/data_dir

# pymongo
# kudu-python==1.2.0
 # && pip3 install kudu-python==1.2.0 -i https://mirrors.aliyun.com/pypi/simple/ --default-timeout=100 \

RUN cp -f /usr/share/zoneinfo/Asia/Chongqing /etc/localtime

WORKDIR /code_workplace/data_receiver/

# CMD ["python3", "main_pulsar_consumer_v7.py", "/etc/config/data_receiver.json"]
#FROM python:3.6.8