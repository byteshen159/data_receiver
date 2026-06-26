from datetime import datetime
import json
import traceback


def parse(dic, logger):
    # 判断是否是需要的阶段，如果不是则过滤
    # ReceiveEvent(收到事件)
    phase = dic.get('phase', '')
    if phase != 'SendToClient' and phase != 'ReceiveEvent':
        return []
    event_type=dic.get("event_type", "")
    if phase == 'ReceiveEvent' and event_type not in ('Order-Rate', 'Order-Origin-Rate','Order-Origin-Rate') :
        return []

    try:
        created_at = dic.get("created_at", "1970-01-01 00:00:00").replace("T", " ").replace("+08:00", "")
        day = int(created_at[0:10].replace("-", ""))
    except Exception as e:
        logger.info(str(e))
        logger.info(traceback.format_exc())
        return []

    message = dic.get('message', {})
    note_type = dic.get('node_type', '')
    if note_type == '': note_type = message.get('node_type', '')

    task_id = dic.get("task_id", "")
    if task_id == "": task_id = message.get('task_id', '')

    task_name = dic.get("task_name", "")
    if task_name == "": task_name = message.get("task_name", "")

    seller_id = dic.get("seller_id", "")
    if seller_id == "": seller_id = message.get("seller_id", "")

    send_id = dic.get("send_id", "")
    if send_id == "": send_id = message.get("send_id", "")

    is_silence_int = 0
    is_silence_v = message.get("is_silence", "")
    if str(is_silence_v).lower() == "true": is_silence_int = 1

    is_exclusive_seller_v = dic.get("is_exclusive_seller", "")
    is_exclusive_seller_int = 0
    if str(is_exclusive_seller_v).lower() == "true": is_exclusive_seller_int = 1

    return [dict(
        day=day,
        trace_id=dic.get("trace_id", ''),
        platform=dic.get("platform", ""),
        shop_id=dic.get("shop_id", ""),
        buyer_id=dic.get("buyer_id", ""),
        order_id=dic.get("order_id", ""),
        phase=phase,
        created_at=created_at,
        event_type=dic.get("event_type", ""),
        order_state=dic.get("order_state", ""),
        payment=int(dic.get("payment", 0)) * 100,
        node_type=note_type,
        task_id=task_id,
        timer_expired=int(dic.get("timer_expired", 0)),
        action=dic.get("action", ""),
        is_silence=is_silence_int,
        seller_id=seller_id,
        task_end_rule=dic.get("task_end_rule", "0"),
        is_exclusive_seller=is_exclusive_seller_int,
        stage=dic.get("stage", 0),
        recommend_goods_id=dic.get("recommend_goods_id", ""),
        task_name=task_name,
        send_id=send_id
    )]
