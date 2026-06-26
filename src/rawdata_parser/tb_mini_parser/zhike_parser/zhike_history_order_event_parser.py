from datetime import datetime


def parse(data,logger):
    if not data:
        return []
    status = data.get("status", "")
    msgtype = data.get("msgtype", "")
    if msgtype != "order":
        return []
    shop_id = data.get("shop_id", "")
    # buyer_nick = data.get("buyer_nick", "")
    payment = data.get("payment", "0")
    order_id = data.get("order_id", "")
    plat_goods_ids = data.get("plat_goods_ids", [])

    if not isinstance(plat_goods_ids, list):
        return []
    try:
        time1 = int(data.get("create_time", 0))
        time_str = datetime.fromtimestamp(time1).strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        return []
    day = int(time_str[0:10].replace("-", ""))

    # 兼容 cnick 脱敏 知客圈人过度期。 待cnick上报稳定，删除该逻辑

    if data.get("real_buyer_nick", "") != '':
        buyer_nick = data.get("real_buyer_nick", "")
    else:
        buyer_nick = data.get("buyer_nick", "")

    res_dic = dict(
        shop_id=shop_id,
        order_id=order_id,
        buyer_nick=str(buyer_nick),
        payment=float(payment),
        status=status,
        time=time1,
        plat_goods_ids=plat_goods_ids,
        original_status='',
        day=day,
        one_id=str(data.get("buyer_nick", "")),
        real_buyer_nick=str(data.get("real_buyer_nick", "")),
    )

    return [res_dic]
