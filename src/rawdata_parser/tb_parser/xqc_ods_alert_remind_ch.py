import traceback
from datetime import datetime

DATETIME_FMT_STR = '%Y-%m-%d %H:%M:%S'


def parse(doc, logger):
    time = str(doc.get("time", ""))
    begin_time = str(doc.get("begin_time", ""))
    end_time = str(doc.get("end_time", ""))

    try:
        datetime.strptime(time, DATETIME_FMT_STR)
    except Exception as e:
        logger.error(f"Time field format failed! Error record: {doc}")
        logger.error(traceback.format_exc())
        return [dict()]

    return [
        dict(
            id=str(doc.get("id", "")),
            source=int(doc.get("source", 0)),
            round=int(doc.get("round", 0)),
            platform=str(doc.get("platform", "")),
            shop_id=str(doc.get("shop_id", "")),
            shop_external_id=str(doc.get("shop_external_id", "")),
            resp_code=int(doc.get("resp_code", 0)),
            resp_msg=str(doc.get("resp_msg", "")),
            time=time,
            day=int(doc.get("day", 0)),
            notify_type=int(doc.get("notify_type", 0)),
            alert_id=str(doc.get("alert_id", "")),
            level=int(doc.get("level", 0)),
            begin_time=begin_time,
            end_time=end_time
        )
    ]
