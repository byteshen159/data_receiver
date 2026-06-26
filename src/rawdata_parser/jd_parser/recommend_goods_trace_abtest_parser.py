import json


def parse(dic, logger):
    message = dic.get('message', [])
    phase = dic.get("phase", "")
    recommend_types = message.get("recommend_type", '')
    if not phase:
        return []
    try:
        # time_str = datetime.fromtimestamp(int(dic.get("msg_time", 0))).strftime("%Y-%m-%d %H:%M:%S")
        created_at = dic.get("created_at", "1970-01-01 00:00:00").replace("T", " ").replace("+08:00", "")
    except Exception as e:
        created_at = "1970-01-01 00:00:00"
    res_dic_list = []
    recommend_goods_ids = message.get("recommend_goods_id", ['']) or ['']
    focus_item_list = message.get("focus_item_list", ['']) or ['']
    if focus_item_list is None:
        return []
    for focus_item in focus_item_list:
        for i, recommend_goods_id in enumerate(recommend_goods_ids):
            tmp_dic = dict(
                platform=dic.get("platform", ""),
                trace_id=dic.get("trace_id", ""),
                shop_id=dic.get("shop_id", ""),
                buyer_id=dic.get("buyer_id", ""),
                order_id=dic.get("order_id", ""),
                phase=phase,
                created_at=created_at,
                seller_id=dic.get("seller_id", ""),
                message_id=message.get("message_id", ""),
                msg_type=message.get("msg_type", ""),
                text=message.get("text", ""),
                node_type=message.get("node_type", ""),
                task_id=message.get("task_id", ""),
                focus_item=focus_item,
                recommend_type=recommend_types[0] if isinstance(recommend_types, list) else '',
                recommend_goods_id=recommend_goods_id,
                detail=dic.get('detail', ''),
                ab_test_task_id=dic.get('ab_test_task_id', ''),
                buyer_group_index=dic.get('buyer_group_index', -1),
                day=int(created_at[0:10].replace("-", ""))
            )
            res_dic_list.append(tmp_dic)
    return res_dic_list
