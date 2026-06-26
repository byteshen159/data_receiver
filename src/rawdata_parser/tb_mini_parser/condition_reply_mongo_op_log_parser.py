from datetime import datetime
import json
import base64
import bson


def parse(dic,logger):
    today = datetime.today()
    doc_encoded = dic.get('doc', "")
    bs = base64.decodebytes(doc_encoded.encode('utf-8'))
    doc = bson.decode(bs)
    if doc.get("create_time"):
        doc["create_time"] = int(doc["create_time"].timestamp())
    if doc.get("update_time"):
        doc["update_time"] = int(doc["update_time"].timestamp())
    # print(doc)
    res_dic = dict(
        cluster_name=str(dic.get('cluster_name', '')),
        db=str(dic.get('db', '')),
        table=str(dic.get('table', '')),
        id=str(dic.get('id', '')),
        op=str(dic.get('op', '')),

        doc=json.dumps(doc, ensure_ascii=False),
        update_des=json.dumps(dic.get('update_des', {}), ensure_ascii=False),

        create_time=int(today.timestamp()),
        day=int(today.strftime('%Y%m%d')),
    )
    # print(res_dic)
    return [res_dic]
