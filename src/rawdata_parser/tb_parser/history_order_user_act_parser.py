from datetime import datetime
import traceback


def parse(data, logger, **kwarg):
    if not data:
        return []
    status = data.get("status", "")
    if status not in ("created", "paid", "closed", "succeeded", "deposited"):
        return []
    msgtype = data.get("msgtype", "")
    if msgtype != "order":
        return []
    if status == "created":
        status = "placed_order"
    elif status == "closed":
        status = "cancel"
    elif status == 'succeeded':
        status = 'complete'
    elif status == 'deposited':
        status = 'front_paid'
    shop_id = data.get("shop_id", "")
    buyer_nick = data.get("buyer_nick", "")
    payment = data.get("payment", "")
    order_id = data.get("order_id", "")
    try:
        time = datetime.fromtimestamp(int(data.get("create_time", 0))).strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        logger.error(traceback.format_exc())
        return []
    day = int(time[0:10].replace("-", ""))
    ch_json = [{
        "shop_id": shop_id,
        "buyer_nick": buyer_nick,
        "plat_goods_id": '',
        "order_id": order_id,
        "act": status,
        "time": time,
        "payment": float(payment),
        "day": day
    }]
    return ch_json
