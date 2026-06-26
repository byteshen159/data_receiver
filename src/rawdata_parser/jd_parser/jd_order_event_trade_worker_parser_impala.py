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

    # 付款
    "paied": "paid",
    "TRADE_PAYMENT": "paid",
    "WAIT_SELLER_STOCK_OUT": "paid",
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


# status等于原始订单状态，这里不再转换订单
def parse(dic, logger):
    original_status = dic.get("status", "")
    plat_goods_ids_set = set()
    try:
        # update_time_datetime = datetime.fromtimestamp(dic.get("updated_at", 0))
        update_time_datetime = json.dumps((dic.get("updated_at", 0)), default=str)
        items = dic.get("jdext", {}).get("items", [])
        for item in items:
            goods_id = item.get("sku_id", "")
            if goods_id:
                plat_goods_ids_set.add(goods_id)
    except Exception as e:
        logger.info(e)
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
    # 如果buyer_nick为空，则调用查订单的SDK进行补充buyer_nick字段
    # if buyer_nick == "" and shop_id != "" and order_id != "":
    #     try:
    #         buyer_nick = get_data(order_id, shop_id, logger, dic)
    #     except Exception as e:
    #         logger.info(e)
    #         logger.info(traceback.format_exc())
    #         logger.info(dic)

    res_dic = dict(
        order_id=order_id,
        shop_id=shop_id,
        buyer_nick=buyer_nick,
        payment=int(dic.get("payment", 0) * 100),
        status=status_exchange(original_status),
        # original_status=original_status,
        update_at=datetime.fromtimestamp(dic.get("updated_at", 0)).strftime("%Y-%m-%d %H:%M:%S.%f"),
        # update_at=update_time_datetime,
        # plat_goods_ids=plat_goods_ids,
        plat_goods_id=list(plat_goods_ids_set),
        day=int(
            (datetime.fromtimestamp(dic.get("updated_at", 0)).strftime("%Y-%m-%d %H:%M:%S"))[0:10].replace("-", "")),
        # day=int(update_time_datetime[0:10].replace("-", "")),
        # day=int(((datetime.strptime(dic.get("updated_at", 0))).strftime("%Y%m%d"))),
        # day=int(update_time_datetime.strftime("%Y%m%d")),

    )
    return [res_dic]


def status_exchange(original_status):
    try:
        return relation_change[original_status]
    except KeyError as e:
        return "not_used"
