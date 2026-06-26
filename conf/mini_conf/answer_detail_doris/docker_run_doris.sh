  IMAGE_NAME="registry-vpc.cn-zhangjiakou.aliyuncs.com/tempai/bigdata-data-receiver"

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

  CONTAINER_NAME="data_receiver_platform_answer_detail_doris"

  docker stop ${CONTAINER_NAME}

  docker rm ${CONTAINER_NAME}

  config_path=/code_workplace/data_receiver/conf/mini_conf/answer_detail_doris/answer_detail_doris.json
  code_path=/data2/code_workplace/data_receiver_docker

  docker run --restart=always -d --net=host --name ${CONTAINER_NAME} \
  -v ${code_path}:/code_workplace/data_receiver \
  -v /data2/tmp/pulsar_receiver_data/data_dir:/data2/tmp/pulsar_receiver_data/data_dir \
  ${IMAGE} \
  python3 /code_workplace/data_receiver/src/main_pulsar_consumer_v7.py ${config_path} 1>/dev/null 2>&1
