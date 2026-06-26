from datetime import datetime
import traceback
import time
import uuid
import json


def parse(src, logger):
    create_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    try:
        alert_time = str(datetime.fromtimestamp(int(src.get("alert_time", 0))))
    except Exception as e:
        logger.error(e)
        logger.error(traceback)
        return {}
    day = int(str.replace(alert_time[0:10], '-', ''))
    ret = {
        "day": day,
        "uid": str(uuid.uuid1()),
        "create_time": create_time,
        "chat_id": src.get("chat_id", ""),
        "alert_json": json.dumps(src.get("alert_json", {}), ensure_ascii=False),
        "alert_time": alert_time,
    }
    return [ret]
