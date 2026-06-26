from datetime import datetime
import traceback
import json, requests


def get_data(order_id, shop_id, logger, data):
    url = f'http://10.0.0.16:81/sdk/trade/info?shop_id={shop_id}&trade_id={order_id}'
    headers = {"K8s-SdkJd": "1"}
    r = requests.get(url, headers=headers, timeout=2)
    # print(r.text)

    if r.text and shop_id != '5f647174138583001830a38e':
        logger.info(order_id)
        logger.info(shop_id)
        logger.info(data)
        logger.info(r.text)
        tmp_dict = json.loads(r.text)
        return tmp_dict.get("buyer_nick", "")
    return ""


# relation_change = {
#     # 创建订单
#     "create": "created",
#     "DengDaiFuKuan": "created",
#     "SuoDing": "created",
#     "LOCKED": "created",
#     "DengDaiFuKuanQueRen": "created",
#     "NOT_PAY": "created",
#     "DengDaiDaYin": "created",
#     "PAUSE": "created",
#     "SUSPEND": "created",
#     "ZanTing": "created",
#     "LOCK": "created",
#
#     # 付款
#     "paied": "paid",
#     "TRADE_PAYMENT": "paid",
#     "WAIT_SELLER_STOCK_OUT": "paid",
#     "WAIT_DELIVERY": "paid",
#     "DengDaiFaHuo": "paid",
#     "DengDaiDaBao": "paid",
#     "DengDaiChuKu": "paid",
#     "WAIT_SELLER_DELIVERY": "paid",
#     # 发货
#     "shipped": "shipped",
#     "DengDaiQueRenShouHuo": "shipped",
#     "WAIT_CONFM": "shipped",
#     "WAIT_GOODS_RECEIVE_CONFIRM": "shipped",
#     "ZiTiTuZhong": "shipped",
#     # 交易成功
#     "success": "succeeded",
#     "FINISHED_L": "succeeded",
#     "ServiceFinished": "succeeded",
#     "FINISH": "succeeded",
#     "WanCheng": "succeeded",
#     # 交易关闭
#     "close": "closed",
#     "TRADE_CANCELED": "closed",
#     "DengDaiTuiKuan": "closed",
#     "ZiTiTuiHuo": "closed",
#     "CANCEL": "closed",
#     "PeiSongTuiHuo": "closed",
#     "PARENT_TRADE_CANCELED": "closed",
# }


relation_change = {
    # 创建订单
    "create": "created",
    "DengDaiFuKuan": "created",
    "NOT_PAY": "created",
    "UNPAID": "created",
    "TRADE_CREATED": "created",

    # 付款
    "paied": "paid",
    "TRADE_PAYMENT": "paid",
    "WAIT_SELLER_STOCK_OUT": "paid",
    "DengDaiChuKu": "paid",
    "WAIT_DELIVERY": "paid",
    "SUSPEND": "paid",
    "PAUSE": "paid",
    "ZanTing": "paid",
    "DengDaiFaHuo": "paid",
    "WAIT_SHIPMENTS": "paid",
    "UN_KNOWN": "paid",
    "DengDaiDaYin": "paid",
    "WAIT_SELLER_DELIVERY": "paid",

    # 发货
    "shipped": "shipped",
    "DengDaiQueRenShouHuo": "shipped",
    "WAIT_CONFM": "shipped",
    "WAIT_GOODS_RECEIVE_CONFIRM": "shipped",
    "ZiTiTuZhong": "shipped",
    "POP_ORDER_OUT_STORAGE": "shipped",

    # 交易成功
    "success": "succeeded",
    "FINISHED_L": "succeeded",
    "ServiceFinished": "succeeded",
    "FINISH": "succeeded",
    "WanCheng": "succeeded",
    "SuoDing": "succeeded",

    # 交易关闭
    "close": "closed",
    "TRADE_CANCELED": "closed",
    "DengDaiTuiKuan": "closed",
    "ZiTiTuiHuo": "closed",
    "CANCEL": "closed",
    "PeiSongTuiHuo": "closed",
    "PARENT_TRADE_CANCELED": "closed",
    "LOCK": "closed"
}


# status等于原始订单状态，这里不再转换订单
def parse(dic, logger):
    original_status = dic.get("status", "")
    plat_goods_ids_list = list()
    plat_goods_names_list = list()
    plat_goods_price_list = list()
    plat_goods_count_list = list()
    try:
        update_time_datetime = datetime.fromtimestamp(dic.get("updated_at", 0))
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
        logger.info(str(dic))
        logger.info(traceback.format_exc())
        return []
    # 这里是老版的商品ID
    # plat_goods_ids = dic.get('item_ids', [])
    # if not isinstance(plat_goods_ids, list):
    #     logger.info(dic)
    #     logger.info("plat_goods_ids is not list")
    #     return []
    buyer_nick = dic.get("buyer_id", "")
    shop_id = dic.get("shop_id", "")
    order_id = dic.get("order_id", "")
    balance_used = dic.get("balance_used", "")
    seller_remark = dic.get("seller_memo", "")
    buyer_remark = dic.get("buyer_remark", "")

    # 如果buyer_nick为空，则调用查订单的SDK进行补充buyer_nick字段
    if buyer_nick == "" and shop_id != "" and order_id != "":
        try:
            # buyer_nick = get_data(order_id, shop_id, logger, dic)
            buyer_nick = ""
        except Exception as e:
            logger.info(e)
            logger.info(traceback.format_exc())
            logger.info(dic)

    res_dic = dict(
        order_id=order_id,
        shop_id=shop_id,
        buyer_nick=buyer_nick,
        payment=int(dic.get("payment", 0) * 100),
        status=status_exchange(original_status),
        original_status=original_status,
        time=update_time_datetime,
        # plat_goods_ids=plat_goods_ids,
        plat_goods_ids=list(plat_goods_ids_list),
        day=int(update_time_datetime.strftime("%Y%m%d")),
        plat_goods_names=list(plat_goods_names_list),
        plat_goods_price=plat_goods_price_list,
        plat_goods_count=plat_goods_count_list,
        balance_used=balance_used,
        seller_remark=seller_remark,
        buyer_remark=buyer_remark,
        seller_id=str(dic.get("seller_id", "")),
        seller_discount=str(dic.get("seller_discount", "")),  # // 商家优惠金额
        order_seller_price=str(dic.get("order_seller_price", "")),  # 订单货款金额（结算金额）
        pay_type=str(dic.get("pay_type", "")),  # 支付方式
        freight_price=str(dic.get("freight_price", ""))  # 商品的运费

    )
    return [res_dic]


def status_exchange(original_status):
    try:
        return relation_change[original_status]
    except KeyError as e:
        return "not_used"
