from datetime import datetime
import traceback
import json, requests


# status等于原始订单状态，这里不再转换订单
def parse(dic,logger):
    try:
        update_time_datetime = datetime.fromtimestamp(dic.get("updated_at", 0))
        day = int(update_time_datetime.strftime("%Y%m%d"))
    except Exception as e:
        logger.info(e)
        logger.info(str(dic))
        logger.info(traceback.format_exc())
        return []

    res_dic = dict(
        platform=str(dic.get("platform",'')),
        order_id=str(dic.get("order_id",'')),
        shop_id=str(dic.get("shop_id",'')),
        buyer_id=str(dic.get("buyer_id",'')),
        channel=str(dic.get("channel",'')),
        refund_id=str(dic.get("refund_id",'')),
        status=str(dic.get("status",'')),
        reason=str(dic.get("reason",'')),
        oid=str(dic.get("oid",'')),
        order_status=str(dic.get("order_status",'')),
        created_at=str(dic.get("created_at",'')),
        updated_at=str(dic.get("updated_at",'')),
        item_id=str(dic.get("item_id",'')),
        desc=str(dic.get("desc",'')),
        real_buyer_nick=str(dic.get("real_buyer_nick",'')),
        refund_fee=str(dic.get("refund_fee",'')),
        day=day
    )
    return [res_dic]

