import traceback
from datetime import datetime


def parse(doc, logger):
    time = str(doc.get("time", "")).replace("T", " ").replace("+08:00", "")
    datetime_fmt_str = '%Y-%m-%d %H:%M:%S'

    try:
        datetime.strptime(time, datetime_fmt_str)
    except Exception:
        logger.error(f"{time} -> {datetime_fmt_str} format failed! Error record: {doc}")
        logger.error(traceback.format_exc())
        return [dict()]

    return [
        dict(
            id=str(doc.get("id", "")),
            platform=str(doc.get("platform", "")),
            shop_id=str(doc.get("shop_id", "")),
            seller_nick=str(doc.get("seller_nick", "")),
            snick=str(doc.get("snick", "")),
            cnick=str(doc.get("cnick", "")),
            employee_name=str(doc.get("employee_name", "")),
            superior_name=str(doc.get("superior_name", "")),
            time=time,
            hour=int(doc.get("hour", "0")),
            day=int(doc.get("date", 0))
        )
    ]
