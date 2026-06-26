import json
from datetime import datetime

relation_change = {
    # 创建订单
    "create": "created",
    # 付款
    "paied": "paid",
    # 发货
    "shipped": "shipped",
    # 交易成功
    "success": "succeeded",
    # 交易关闭
    "failed": "closed",
}


def parse(dic, logger):
    original_status = dic.get("status", "")
    try:
        update_time_datetime = datetime.fromtimestamp(dic.get("updated_at", 0))
    except Exception as e:
        print(e)
        return []
    # 这里是老版的商品ID
    tbext = dic.get('tbext', {})
    plat_goods_ids = []
    items = tbext.get('Items', [])
    for one in items:
        item1 = one.get("ItemID", "")
        if item1 != "":
            plat_goods_ids.append(item1)

    if not isinstance(plat_goods_ids, list):
        return []

    res_dic = dict(
        order_id=dic.get("order_id", ""),
        shop_id=dic.get("shop_id", ""),
        buyer_nick=dic.get("buyer_id", ""),
        payment=dic.get("payment", 0),
        status=status_exchange(original_status),
        original_status=original_status,
        time=update_time_datetime,
        plat_goods_ids=plat_goods_ids,
        day=int(update_time_datetime.strftime("%Y%m%d")),
    )
    return [res_dic]


def status_exchange(original_status):
    try:
        return relation_change[original_status]
    except KeyError as e:
        return "not_used"
