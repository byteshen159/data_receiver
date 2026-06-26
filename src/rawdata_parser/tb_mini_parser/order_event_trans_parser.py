from datetime import datetime
import traceback


def parse(dic, logger):
    try:
        time_str = datetime.fromtimestamp(dic.get("updated_at", 0)).strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        logger.info(traceback.format_exc())
        return []
    plat_goods_id_tmp = dic.get('item_ids', [])
    if not isinstance(plat_goods_id_tmp, list):
        logger.info("item_ids is not array, drop it")
        return []

    if dic.get("real_buyer_nick", "") != '':
        buyer_nick = dic.get("real_buyer_nick", "")
    else:
        buyer_nick = dic.get("buyer_id", "")


    res_dic = dict(
        order_id=dic.get("order_id", ""),
        shop_id=dic.get("shop_id", ""),
        buyer_nick=buyer_nick,
        # 新增脱敏字段real_buyer_nick 2022-08-04
        # by:yangboxiao@temptech.com
        real_buyer_nick=dic.get("real_buyer_nick", ""),
        payment=float(dic.get("payment", "0")),
        status=dic.get("status", ""),
        time=dic.get("updated_at", 0),
        plat_goods_ids=dic.get('item_ids', []),
        original_status='',
        day=int(time_str[0:10].replace("-", "")),
        one_id=dic.get("buyer_id", ""),
    )
    return [res_dic]

