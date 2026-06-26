from datetime import datetime
import traceback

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


def parse(dic, logger):
    str_mid = ','
    jdext = dic.get('jdext', {})

    # 获取嵌套json字段
    if not isinstance(jdext, dict):
        jdext = dict()
    parent_id = str(jdext.get('parent_id', ''))
    order_id = str(dic.get('order_id', ''))
    original_status = dic.get("status", "")

    # 1. 判断是否有父订单(空值或者0)【jdext.parent_id】
    if parent_id != '' and parent_id != '0':
        # 2. 判断父订单是否有下划线
        if '_' not in parent_id:
            order_prefix = order_id.split("_")[0] + '_'
            tid = order_prefix + parent_id
        else:
            tid = parent_id
    else:
        tid = order_id

    try:
        update_time_datetime = datetime.fromtimestamp(dic.get("updated_at", 0))
    except Exception as e:
        logger.info(str(e))
        logger.info(traceback.format_exc())
        return []
    res_dic = dict(
        platform=str(dic.get('platform', '')),
        shop_id=str(dic.get('shop_id', '')),
        child_id=order_id,
        parent_id=parent_id,
        tid=tid,
        buyer_nick=str(dic.get('buyer_id', '')),
        payment=int(dic.get("payment", 0) * 100),
        original_status=original_status,
        status=status_exchange(original_status),
        update_time=update_time_datetime.strftime("%Y-%m-%d %H:%M:%S.%f"),
        item_ids=str_mid.join(dic.get('item_ids', [])),
        day=int(update_time_datetime.strftime("%Y%m%d"))
    )
    return [res_dic]


def status_exchange(original_status):
    try:
        return relation_change[original_status]
    except KeyError as e:
        return "not_used"
