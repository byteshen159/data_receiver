import logging
import traceback
from datetime import datetime, timedelta, timezone


def parse(doc, logger):
    utc_local_offset_hours = 8
    datetime_sec_str_fmt = '%Y-%m-%d %H:%M:%S'

    # read data from doc
    is_finished = str(doc.get("is_finish", "False"))
    local_time = str(doc.get("time", ""))
    finish_time = str(doc.get("finish_time", ""))
    update_time = doc.get("update_time", "").split('.')[0]

    tz = timezone(timedelta(hours=utc_local_offset_hours))

    # check data format
    try:
        if local_time:
            datetime.strptime(local_time, datetime_sec_str_fmt)
        if finish_time:
            datetime.strptime(finish_time, datetime_sec_str_fmt)
        if update_time:
            datetime.strptime(update_time, datetime_sec_str_fmt)
    except Exception:
        logger.error("error message:", doc)
        logger.error(traceback.format_exc())
        return []

    # transform data
    if update_time:
        update_time = datetime.strptime(update_time, datetime_sec_str_fmt).astimezone(tz)
    else:
        update_time = datetime.now().astimezone(tz)

    return [
        dict(
            id=str(doc.get("id", "")),
            platform=str(doc.get("platform", "")),
            level=int(doc.get("level", 0)),
            warning_type=str(doc.get("warning_type", "")),
            dialog_id=str(doc.get("dialog_id", "")),
            message_id=str(doc.get("message_id", "")),
            time=local_time,
            day=int(doc.get("date", 0)),
            is_finished=is_finished,
            status=int(doc.get("status", 0)),
            finish_time=finish_time,
            seller_nick=str(doc.get("seller_nick", "")),
            shop_id=str(doc.get("shop_id", "")),
            snick=str(doc.get("snick", "")),
            cnick=str(doc.get("cnick", "")),
            open_uid=str(doc.get("open_uid", "")),
            buyer_one_id=str(doc.get("buyer_one_id", "")),
            employee_name=str(doc.get("employee_name", "")),
            superior_name=str(doc.get("superior_name", "")),
            handler=str(doc.get("handler", "")),
            note=str(doc.get("note", "")),
            remind_num=int(doc.get("remind_num", 0)),
            remind_time=int(doc.get("remind_time", 0)),
            update_time=update_time
        )
    ]
