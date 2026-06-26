# coding:utf-8
from datetime import datetime


def parse(dic, logger):
    try:
        time_str = dic.get("modified", "")
    except Exception as e:
        return []
    tid = dic.get('tid', "")
    if tid == "":
        return []
    res_dic = dict(
        code=dic.get("code", 0),
        tid=dic.get("tid", ''),
        oid=dic.get("oid", ''),
        refund_id=dic.get("refund_id", ''),
        seller_nick=str(dic.get("seller_nick", '')),
        buyer_nick=dic.get("buyer_nick", ''),
        real_buyer_nick=dic.get("real_buyer_nick", ""),
        created=str(dic.get("created", '')),
        modified=str(dic.get("modified", '')),
        order_status=str(dic.get("order_status", '')),
        status=str(dic.get("status", '')),
        good_status=str(dic.get("good_status", '')),
        payment=str(dic.get("payment", '')),
        title=str(dic.get("title", '')),
        price=str(dic.get("price", '')),
        message=dic.get("message", ''),
        cs_status=dic.get("cs_status", ''),
        num=str(dic.get("num", '')),
        good_return_time=str(dic.get("good_return_time", '')),
        refund_phase=str(dic.get("refund_phase", '')),
        has_good_return=str(dic.get("has_good_return", '')),
        reason=str(dic.get("reason", '')),
        desc=str(dic.get("desc", '')),
        num_iid=str(dic.get("num_iid", '')),
        sku=str(dic.get("sku", '')),
        day=int(time_str[0:10].replace("-", ""))

    )
    return [res_dic]
