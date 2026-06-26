import json
from datetime import datetime, timedelta


def parse(dic, logger):
    try:
        time_str = datetime.fromtimestamp(dic.get("updated_at", 0)).strftime("%Y-%m-%d %H:%M:%S")
        day = int(time_str[0:10].replace("-", ""))
    except Exception as e:
        return []

    res_dic = dict(
        platform=str(dic.get("platform", '')),
        order_id=str(dic.get("order_id", '')),
        shop_id=str(dic.get("shop_id", '')),
        buyer_nick=str(dic.get("buyer_id", '')),
        real_buyer_nick=dic.get("real_buyer_nick", ""),
        channel=str(dic.get("channel", '')),
        oid=str(dic.get("oid", '')),
        refund_id=str(dic.get("refund_id", '')),
        created_at=dic.get("created_at", 0),
        updated_at=dic.get("updated_at", 0),
        status=str(dic.get("status", '')),
        order_status=str(dic.get("order_status", '')),
        reason=str(dic.get("reason", '')),
        desc=str(dic.get("desc", '')),
        item_id=str(dic.get("item_id", '')),
        refund_fee=str(dic.get("refund_fee", '')),
        day=day
    )
    return [res_dic]

