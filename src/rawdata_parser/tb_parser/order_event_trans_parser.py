from datetime import datetime


def parse(dic, logger):
    try:
        time_str = datetime.fromtimestamp(dic.get("updated_at", 0)).strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        return []
    plat_goods_id_tmp = dic.get('item_ids', [])
    if not isinstance(plat_goods_id_tmp, list):
        logger.info("item_ids is not array, drop it")
        return []
    res_dic = dict(
        order_id=dic.get("order_id", ""),
        shop_id=dic.get("shop_id", ""),
        buyer_nick=dic.get("buyer_id", ""),
        payment=float(dic.get("payment", "0")),
        status=dic.get("status", ""),
        time=dic.get("updated_at", 0),
        plat_goods_ids=dic.get('item_ids', []),
        original_status='',
        day=int(time_str[0:10].replace("-", "")),
    )
    return [res_dic]
