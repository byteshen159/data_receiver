from datetime import datetime
import traceback


def parse(dic, logger):
    try:
        time_dt = datetime.fromtimestamp(dic.get("send_time", 0))
    except Exception as e:
        logger.info(e)
        logger.info(traceback.format_exc())
        return []
    return [dict(
        platform=dic.get("platform", ""),
        task_id=dic.get("task_id", ""),
        shop_id=str(dic.get("shop_id", "")),
        sub_nick=dic.get("sub_nick", ""),
        buyer_nick=dic.get("buyer_nick", ""),
        send_time=dic.get("send_time", 0),
        status=dic.get("status", 0),
        reason=dic.get("reason", ""),
        send_time_str=time_dt.strftime("%Y-%m-%d %H:%M:%S"),
        day=int(time_dt.strftime("%Y%m%d")),
    )]
