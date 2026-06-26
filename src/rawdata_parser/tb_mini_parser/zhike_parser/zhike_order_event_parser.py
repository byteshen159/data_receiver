from datetime import datetime
import traceback


def parse(dic, logger):
    try:
        time_str = datetime.fromtimestamp(dic.get("updated_at", 0)).strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        logger.error(e)
        logger.error(traceback.format_exc())
        return []
    plat_goods_id_tmp = dic.get('item_ids', [])
    if not isinstance(plat_goods_id_tmp, list):
        return []

    # 兼容 cnick 脱敏 知客圈人过度期。 待cnick上报稳定，删除该逻辑

    if dic.get("real_buyer_nick", "") != '':
        buyer_nick = dic.get("real_buyer_nick", "")
    else:
        buyer_nick = dic.get("buyer_id", "")

    res_dic = dict(
        shop_id=dic.get("shop_id", ""),
        order_id=dic.get("order_id", ""),
        buyer_nick=str(buyer_nick),
        payment=float(dic.get("payment", "0")),
        status=dic.get("status", ""),
        time=dic.get("updated_at", 0),
        plat_goods_ids=plat_goods_id_tmp,
        original_status='',
        day=int(time_str[0:10].replace("-", "")),
        one_id=str(dic.get("buyer_id", "")),
        real_buyer_nick=str(dic.get("real_buyer_nick", "")),

    )
    return [res_dic]
