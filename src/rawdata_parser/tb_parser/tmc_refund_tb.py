# coding:utf-8
from datetime import datetime
import json


def parse(dic, logger):
    try:
        time_str = str(datetime.strptime(dic.get("modified", ""), '%Y-%m-%d %H:%M:%S.%f'))
    except Exception as e:
        return []
    tid = dic.get('tid', "")
    if tid == "":
        return []
    res_dic = dict(
        buyer_nick=dic.get("buyer_nick", ''),
        refund_phase=dic.get("refund_phase", ''),
        refund_fee=dic.get("refund_fee", ''),
        channel=dic.get("channel", ''),
        modified=dic.get("modified", ''),
        bill_type=dic.get("bill_type", ''),
        oid=str(dic.get("oid", '')),
        seller_nick=dic.get("seller_nick", ''),
        refund_id=str(dic.get("refund_id", '')),
        tid=str(dic.get("tid", '')),
        day=int(time_str[0:10].replace("-", ""))

    )
    return [res_dic]
