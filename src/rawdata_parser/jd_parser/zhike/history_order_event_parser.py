from datetime import datetime
import traceback

relation_change = {
    # 创建订单
    "create": "created",
    "DengDaiFuKuan": "created",
    "NOT_PAY": "created",

    # 付款
    "paied": "paid",
    "TRADE_PAYMENT": "paid",
    "WAIT_SELLER_STOCK_OUT": "paid",
    # "WAIT_DELIVERY": "paid",
    "DengDaiChuKu": "paid",
    # 发货
    "shipped": "shipped",
    "DengDaiQueRenShouHuo": "shipped",
    "WAIT_CONFM": "shipped",
    "WAIT_GOODS_RECEIVE_CONFIRM": "shipped",
    "ZiTiTuZhong": "shipped",
    # 交易成功
    "success": "succeeded",
    "FINISHED_L": "succeeded",
    "ServiceFinished": "succeeded",
    "FINISH": "succeeded",
    "WanCheng": "succeeded",
    # 交易关闭
    "close": "closed",
    "TRADE_CANCELED": "closed",
    "DengDaiTuiKuan": "closed",
    "ZiTiTuiHuo": "closed",
    "CANCEL": "closed",
    "PeiSongTuiHuo": "closed",
    "PARENT_TRADE_CANCELED": "closed",
}


def status_exchange(original_status):
    try:
        return relation_change[original_status]
    except KeyError as e:
        return "not_used"


def parse(dic, logger):
    if not dic:
        return []
    status = dic.get("status", "")
    msgtype = dic.get("msgtype", "")
    if msgtype != "order":
        return []
    shop_id = dic.get("shop_id", "")
    buyer_nick = dic.get("buyer_nick", "")
    payment = int(float(dic.get("payment", "0")) * 100)
    order_id = dic.get("order_id", "")
    plat_goods_ids = dic.get("plat_goods_ids", [])
    if not isinstance(plat_goods_ids, list):
        logger.info(dic)
        logger.info("order date plat_goods_ids is not list type")
        return []

    plat_goods_names = dic.get("plat_goods_names", [])
    if not isinstance(plat_goods_names, list):
        plat_goods_names = []

    plat_goods_price = dic.get("plat_goods_price", [])
    if not isinstance(plat_goods_price, list):
        plat_goods_price = []

    plat_goods_count = dic.get("plat_goods_count", [])
    if not isinstance(plat_goods_count, list):
        plat_goods_count = []

    balance_used = dic.get("balance_used", "")
    seller_remark = dic.get("seller_memo", "")
    buyer_remark = dic.get("buyer_remark", "")

    try:
        time1 = int(dic.get("update_time", 0))
        dt = datetime.fromtimestamp(time1)
        time_str = dt.strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        logger.info(dic)
        logger.info("time format is error")
        logger.info(traceback.format_exc())
        return []

    day = int(time_str[0:10].replace("-", ""))
    ch_json = dict(
        order_id=order_id,
        shop_id=shop_id,
        buyer_nick=buyer_nick,
        payment=payment,
        status=status_exchange(status),
        time=dt,
        plat_goods_ids=plat_goods_ids,
        original_status=status,
        day=day,
        plat_goods_names=plat_goods_names,
        plat_goods_price=plat_goods_price,
        plat_goods_count=plat_goods_count,
        balance_used=balance_used,
        seller_remark=seller_remark,
        buyer_remark=buyer_remark,
        seller_id=dic.get("seller_id", ""),
        seller_discount=dic.get("seller_discount", ""),  # // 商家优惠金额
        order_seller_price=dic.get("order_seller_price", ""),  # 订单货款金额（结算金额）
        pay_type=dic.get("pay_type", ""),  # 支付方式
        freight_price=dic.get("freight_price", "")  # 商品的运费
    )
    return [ch_json]
