# coding:utf-8
from datetime import datetime
import json


def parse(dic, logger):
    try:
        time_str = datetime.fromtimestamp(dic.get("timestamp_ms", 0)/1000).strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        return []
    shop_id = dic.get('shop_id', '')
    if shop_id == '':
        return []

    res_dic = dict(
        shop_id=str(dic.get("shop_id", "")),  # 平台信息
        sub_nick=str(dic.get("sub_nick", "")),
        timestamp_ms=dic.get("timestamp_ms", 0),
        type=str(dic.get("type", "")),  # 1
        properties=json.loads(json.dumps(dic.get("properties", 0))),
        day=int(time_str[0:10].replace("-", "")),
        decision_id=str(dic.get("decision_id", "")),
        position=str(dic.get("position", "")),
        flow_id=str(dic.get("flow_id", ""))

    )
    return [res_dic]
