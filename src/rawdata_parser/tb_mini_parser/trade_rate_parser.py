from datetime import datetime
import json
import uuid as uuid_tool


def parse(dic, logger):
    try:
        # time_str = datetime.fromtimestamp(dic.get("created", 0)).strftime("%Y-%m-%d %H:%M:%S")
        # time_str = dic.get("created", "1970-01-01 00:00:00")
        time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        item_price_res = dic.get("item_price", "")
        # uuid_str=str(uuid_tool.uuid4())
        if item_price_res == "":
            item_price_res = 0

    except Exception as e:
        time_str = "1970-01-01 00:00:00"
    if dic.get("result", "") == 'good':
        return []
    res_dic = dict(
        # uuid=uuid_str,
        platform=dic.get("platform", ""),
        shop_id=dic.get("shop_id", ""),
        trade_id=dic.get("trade_id", ""),
        role=dic.get("role", ""),
        rate=dic.get("rate", 0),
        result=dic.get("result", ""),
        nick=dic.get("nick", ""),
        rated_nick=dic.get("rated_nick", ""),
        content=dic.get("content", ""),
        valid_score=str(dic.get("valid_score", "")),
        created=time_str,
        item_price=float(item_price_res),
        item_title=dic.get("item_title", ""),
        num_iid=str(dic.get("num_iid", "")),
        oid=dic.get("oid", ""),
        tid=dic.get("tid", ""),
        real_buyer_nick=dic.get("real_buyer_nick", ""),
        day=int(time_str[0:10].replace("-", "")),
    )
    return [res_dic]
