from datetime import datetime


def parse(dic, logger):
    try:
        time_str = datetime.fromtimestamp(dic.get("updated_at", 0)).strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        return []
    plat_goods_id_tmp = dic.get('item_ids', [])
    if not isinstance(plat_goods_id_tmp, list):
        return []

    items = dic.get("item_infos", [])
    plat_goods_ids_list = list()
    sku_id_ids_list = list()
    plat_goods_names_list = list()
    plat_goods_price_list = list()
    plat_goods_count_list = list()
    for item in items:
        goods_id = item.get("item_id", "")
        sku_id = item.get("sku_id", "")
        goods_name = item.get("item_name", "")
        goods_price = float(item.get("price", 0))
        goods_count = int(item.get("count", 0))
        if goods_id:
            plat_goods_ids_list.append(goods_id)
            sku_id_ids_list.append(sku_id)
            plat_goods_names_list.append(goods_name)
            plat_goods_price_list.append(goods_price)
            plat_goods_count_list.append(goods_count)
    refund_ids = []
    for refund in dic.get("refund_infos", []):
        if refund.get("refund_id", ""):
            refund_ids.append(refund.get("refund_id", ""))

    res_dic = dict(
        order_id=dic.get("order_id", ""),
        shop_id=dic.get("shop_id", ""),
        buyer_nick=dic.get("buyer_id", ""),
        real_buyer_nick=dic.get("real_buyer_nick", ""),
        payment=float(dic.get("payment", "0")),
        status=dic.get("status", ""),
        time=dic.get("updated_at", 0),
        pay_time=dic.get("pay_time", ""),
        create_time=dic.get("create_time", ""),
        refund_ids=refund_ids,
        plat_goods_ids=plat_goods_ids_list,
        sku_id_ids=sku_id_ids_list,
        plat_goods_names=list(plat_goods_names_list),
        plat_goods_price=plat_goods_price_list,
        plat_goods_count=plat_goods_count_list,
        step_trade_status=dic.get('step_trade_status', ''),
        step_paid_fee=float(dic.get('step_paid_fee', 0)),
        day=int(time_str[0:10].replace("-", "")),
    )
    return [res_dic]
