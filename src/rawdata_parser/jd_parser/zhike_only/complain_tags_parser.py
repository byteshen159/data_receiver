from datetime import datetime, timedelta
import traceback
import json


def parse(dic, logger):
    try:
        tags = dic.get("tags", {})
        res_dic_list = [dict(
            buyer_nick=str(dic.get('buyer_id', '')),
            shop_id=str(dic.get('shop_id', '')),
            tag=str(k),
            plat_goods_id=int(dic.get('plat_goods_id', 0)),
            in_ts=datetime.fromtimestamp(v),
            out_ts=datetime.fromtimestamp(v) + timedelta(days=90),
            day=int(dic.get("day", 19000101))
        ) for k, v in tags.items()]
    except Exception as e:
        logger.info(e)
        logger.info(traceback.format_exc())
        return []
    return res_dic_list
