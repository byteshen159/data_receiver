from datetime import datetime, timedelta
import traceback
import json


def parse(dic, logger):
    try:
        dt = datetime.strptime(dic.get("update_time", "1970-01-01 00:00:00"), '%Y-%m-%d %H:%M:%S')
        day = int(dt.strftime('%Y%m%d'))
    except Exception as e:
        logger.info(e)
        logger.info(traceback.format_exc())
        return []
    res_dct = dict(
        platform=dic.get("platform", ""),
        task_id=dic.get("task_id", ""),
        shop_id=dic.get("shop_id", ""),
        update_time=dic.get("update_time", ""),
        status=dic.get("status", ""),
        update_desc=dic.get("update_desc", ""),
        attrs=dic.get("attrs", ""),
        day=day,

    )
    return [res_dct]