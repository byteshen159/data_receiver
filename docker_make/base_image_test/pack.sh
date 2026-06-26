#!/bin/bash

GROUP=bigdata
SERVER_NAME=data-receiver

# modify your version, simple
VERSION=base.v2.7

docker rmi ${GROUP}-${SERVER_NAME}:${VERSION} --force || echo "skip docker rmi ${GROUP}-${SERVER_NAME}:${VERSION}"

docker build --network=host -f ./Dockerfile -t ${GROUP}-${SERVER_NAME}:${VERSION} ./

docker_build_state=$?
if [[ ${docker_build_state} -ne 0 ]]; then
  echo "ERROR: ====== pack failed ======"
  exit 1
fi

echo "docker build done"

echo "push to image hub"

docker tag ${GROUP}-${SERVER_NAME}:${VERSION} registry.cn-zhangjiakou.aliyuncs.com/tempai/${GROUP}-${SERVER_NAME}:${VERSION}

echo registry.cn-zhangjiakou.aliyuncs.com/tempai/${GROUP}-${SERVER_NAME}:${VERSION}

# docker push registry.cn-zhangjiakou.aliyuncs.com/tempai/${GROUP}-${SERVER_NAME}:${VERSION}

push_state=0
if [[ ${push_state} -ne 0 ]]; then
  echo "ERROR: ====== push to registry failed ======"
  exit 1
fi

echo "push to image done"
