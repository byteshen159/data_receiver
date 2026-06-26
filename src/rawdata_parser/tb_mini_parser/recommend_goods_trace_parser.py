import json


def parse(dic, logger):
    if dic.get('client_mode'):
        return []
    try:
        # time_str = datetime.fromtimestamp(int(dic.get("msg_time", 0))).strftime("%Y-%m-%d %H:%M:%S")
        created_at = dic.get("created_at", "1970-01-01 00:00:00").replace("T", " ").replace("+08:00", "")
    except Exception as e:
        created_at = "1970-01-01 00:00:00"
    message = dic.get('message', [])
    res_dic = [dict(
        trace_id=dic.get("trace_id", ""),
        platform=dic.get("platform", ""),
        shop_id=dic.get("shop_id", ""),
        buyer_id=dic.get("buyer_id", ""),
        order_id=dic.get("order_id", ""),
        phase=dic.get("phase", ""),
        created_at=created_at,
        seller_id=dic.get("seller_id", ""),
        message_id=message.get("message_id", ""),
        msg_type=message.get("msg_type", ""),
        text=message.get("text", ""),
        node_type=message.get("node_type", ""),
        task_id=message.get("task_id", ""),
        recommend_type=message.get("recommend_type", [])[0] if isinstance(message.get("recommend_type", ''),
                                                                          list) else message.get("recommend_type", ''),
        recommend_goods_id=goods_id,
        day=int(created_at[0:10].replace("-", ""))
    ) for i, goods_id in enumerate(message.get("recommend_goods_id", []))]
    return res_dic
