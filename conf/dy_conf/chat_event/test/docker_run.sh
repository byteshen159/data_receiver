IMAGE_NAME="registry.cn-zhangjiakou.aliyuncs.com/tempai/bigdata-data-receiver"

if [ ! -n "$1" ] ;then
  echo "miss image version!"
  exit 1
fi

IMAGE=${IMAGE_NAME}":"${1}

docker pull $IMAGE
if [ $? != 0 ];then
  echo "Pull image filed!!!"
  exit 1
fi

CONTAINER_NAME="data-receiver-dy-chat-event"

docker stop ${CONTAINER_NAME}

docker rm ${CONTAINER_NAME}

docker run --restart=always -d --net=host --name ${CONTAINER_NAME} \
    -v /var/log/temp/data_receiver/dy:/var/log/temp/data_receiver/dy \
    -v ${PWD}:/etc/config \
    ${IMAGE} \
    python3 main_pulsar_consumer_v7.py /etc/config/data_receiver.json