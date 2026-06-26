# **python data receiver**

## *key words: pulsar, kudu, impala, clickhouse, data_receiver, docker*

### 一、python环境相关依赖包
pip3 install ratelimiter 速率控制\
pip3 install clickhouse_driver \
pip3 install fastparquet\
pip3 install pandas==1.0.5\
pip3 install pulsar_client>=2.6.0 \
pip3 install bson

### 二、容器打镜像
1 git clone xxx  
2 cd docker_make  
3 docker build -t 'docker_python_data_receiver:v1' . 
#### 2.1 容器环境镜像说明
 - 注意修改`/conf/docker_run.sh`中的`IMAGE_NAME`变量，指定镜像名称
```shell
#线上环境（淘宝）
IMAGE_NAME="registry-vpc.cn-zhangjiakou.aliyuncs.com/tempai/bigdata-data-receiver"
#线上环境（抖音，快手，拼多多，京东）
IMAGE_NAME="registry.cn-zhangjiakou.aliyuncs.com/tempai/bigdata-data-receiver"
#测试环境
IMAGE_NAME="registry.cn-zhangjiakou.aliyuncs.com/tempai/bigdata-data-receiver"
```
### 三、使用说明
#### 1、parquet表高可用配置 
"hdfs_host": "v1mini-bigdata-002;v1mini-bigdata-003",\
分号分隔，填写ha namenode的ip地址，原理使用hdfs.clent的高可用方法， \
pulsar_to_parquet 也加入了IP 端口打开检测功能

#### 2、docker容器启动方法
2.1 写好docker_run.sh脚本\
2.2 执行 sh docker_run.sh base.v2.8

### 四、建议
1、 开发按照这里面的命令规范来，配置文件后缀表名是kudu, parquet, clickhouse类型
