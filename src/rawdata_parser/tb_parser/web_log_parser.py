from _datetime import datetime
import json
import traceback


def parse(dic, logger):
    try:
        time_str = datetime.fromtimestamp(dic.get("time", 0) / 1000).strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        time_str = "1970-01-01 00:00:00"
        logger.info(traceback.format_exc())
    properties = dic.get("properties", {})
    day_str = (time_str[0:10].replace("-", ""))
    return [dict(
        app_id=properties.get("app_id", ""),
        distinct_id=dic.get("distinct_id", ""),
        track_id=str(dic.get("_track_id", "")),
        platform=properties.get("platform", ""),
        channel=properties.get("channel", ""),
        type=dic.get("type"),
        event=dic.get("event"),
        url=properties.get("$url", ""),
        url_path=properties.get("$url_path", ""),
        title=properties.get("$title", ""),
        properties=str(json.dumps(properties, ensure_ascii=False)),
        create_time=time_str,
        day=int(day_str),
    )]
