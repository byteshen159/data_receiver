from datetime import datetime
import traceback
import json

# 只接入顾家和方太的京东订单
CUSTOM_SHOP_IDS = ("6143eec86ebd17000d941c60", "6143edddfb530f000dc16188", "5cac112e98ef4100118a9c9f",
                   "60e4192bf7d2f001ca988e52")


# status等于原始订单状态，这里不再转换订单
def parse(dic, logger):
    original_status = dic.get("status", "")
    plat_goods_ids_list = list()
    plat_goods_names_list = list()
    plat_goods_price_list = list()
    plat_goods_count_list = list()
    try:
        updated_at_datetime = datetime.fromtimestamp(dic.get("updated_at", 0))
        pay_time_dt = None
        if dic.get("pay_time", None):
            pay_time = dic.get("pay_time", "1970-01-01 00:00:00")
            pay_time_dt = datetime.strptime(pay_time, "%Y-%m-%d %H:%M:%S")
        items = dic.get("jdext", {}).get("items", [])
        for item in items:
            goods_id = item.get("sku_id", "")
            goods_name = item.get("sku_name", "")
            goods_price = str(item.get("price", 0))
            goods_count = str(item.get("count", 0))
            if goods_id:
                plat_goods_ids_list.append(goods_id)
                plat_goods_names_list.append(goods_name)
                plat_goods_price_list.append(goods_price)
                plat_goods_count_list.append(goods_count)
    except Exception as e:
        logger.info(e)
        logger.info(traceback.format_exc())
        return []
    buyer_nick = dic.get("buyer_id", "")
    shop_id = dic.get("shop_id", "")
    if shop_id not in CUSTOM_SHOP_IDS:
        return []
    order_id = dic.get("order_id", "")
    # 转化后的订单状态
    status_v2 = dic.get("status_v2", "")
    time_dt = (pay_time_dt if status_v2 == 'paid' else updated_at_datetime)
    if time_dt is None:
        time_dt = updated_at_datetime
    res_dic = dict(
        platform=dic.get("platform", "jd"),
        shop_id=shop_id,
        order_id=order_id,
        buyer_nick=buyer_nick,
        payment=int(dic.get("payment", 0) * 100),
        status=status_v2,
        original_status=original_status,
        time=time_dt.strftime("%Y-%m-%d %H:%M:%S"),
        pay_time=pay_time_dt.strftime("%Y-%m-%d %H:%M:%S") if pay_time_dt else "",
        updated_at=updated_at_datetime.strftime("%Y-%m-%d %H:%M:%S"),
        plat_goods_ids=plat_goods_ids_list,
        plat_goods_names=list(plat_goods_names_list),
        plat_goods_price=plat_goods_price_list,
        plat_goods_count=plat_goods_count_list,
        day=int(time_dt.strftime("%Y%m%d")),
    )
    return [res_dic]
