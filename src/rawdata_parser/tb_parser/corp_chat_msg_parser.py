import traceback
from _datetime import datetime
import json


def parse(dic, logger):
    # logger.info(list_dic)
    tolist = dic.get('tolist', [])
    if not isinstance(tolist, list):
        logger.error("tolist type is not array, so drop this one data")
        logger.info(tolist)
        return []
    try:
        msgtime = dic.get('msgtime', 28800)
        day = int(datetime.fromtimestamp(int(msgtime / 1000)).strftime('%Y%m%d'))
        content = json.dumps(json.loads(dic.get("content", '{}')), ensure_ascii=False)
    except Exception as e:
        logger.error(traceback.format_exc())
        day = 19700101
        msgtime = 28800
    res_dic = dict(
        action=dic.get("action", ""),
        channel=dic.get("channel", ""),
        content=content,
        corpid=dic.get("corpid", ""),
        msgid=dic.get("msgid", ""),
        msgtime=msgtime,
        msgtype=dic.get("msgtype", ""),
        platform=dic.get("platform", ""),
        roomid=dic.get("roomid", ""),
        sourcetype=dic.get("sourcetype", -1),
        tolist=tolist,
        day=day,
    )
    res_dic['from'] = dic.get("from", ""),
    return [res_dic]
