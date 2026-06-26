IMAGE_NAME="registry.cn-zhangjiakou.aliyuncs.com/tempai/bigdata-data-receiver"

if [ ! -n "$1" ]; then
  echo "miss image version!"
  exit 1
fi

IMAGE=${IMAGE_NAME}":"${1}

# docker pull $IMAGE
#if [ $? != 0 ];then
#  echo "Pull image filed!!!"
#  exit 1
#fi

CONTAINER_NAME="data_receiver_jd_fishpond_conversion_clickhouse_ch"

docker stop ${CONTAINER_NAME}

docker rm ${CONTAINER_NAME}

host_project_path=/data2/code_workplace/data_receiver_docker
host_data_paht=/data2/tmp/pulsar_receiver_data/data_dir

container_project_path=/code_workplace/data_receiver
container_data_path=/data2/tmp/pulsar_receiver_data/data_dir

container_project_main_path=${container_project_path}/src/main_pulsar_consumer_v7.py
container_project_config_path=${container_project_path}/conf/jd_conf/zhike/fishpond_conversion_clickhouse/fishpond_conversion_clickhouse_test.json

docker run --restart=always -d --net=host --name ${CONTAINER_NAME} \
-v ${host_project_path}:${container_project_path} \
-v ${host_data_paht}:${container_data_path} \
${IMAGE} \
python3 ${container_project_main_path} ${container_project_config_path} 1>/dev/null 2>&1

