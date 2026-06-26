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


def parse(data, logger):
    if not data:
        return []
    status = data.get("status", "")
    msgtype = data.get("msgtype", "")
    if msgtype != "order":
        return []
    shop_id = data.get("shop_id", "")
    buyer_nick = data.get("buyer_nick", "")
    payment = int(float(data.get("payment", "0")) * 100)
    order_id = data.get("order_id", "")
    plat_goods_ids = data.get("plat_goods_ids", [])
    if not isinstance(plat_goods_ids, list):
        logger.info(data)
        logger.info("order date plat_goods_ids is not list type")
        return []
    try:
        time1 = int(data.get("update_time", 0))
        dt = datetime.fromtimestamp(time1)
        time_str = dt.strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        logger.info(data)
        logger.info("time format is error")
        logger.info(traceback.format_exc())
        return []
    day = int(time_str[0:10].replace("-", ""))
    ch_json = {
        "order_id": order_id,
        "shop_id": shop_id,
        "buyer_nick": buyer_nick,
        "payment": payment,
        "status": status_exchange(status),
        "time": dt,
        "plat_goods_ids": plat_goods_ids,
        "original_status": status,
        "day": day
    }
    return [ch_json]
