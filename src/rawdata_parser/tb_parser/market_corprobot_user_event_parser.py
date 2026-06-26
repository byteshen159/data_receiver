import traceback
from datetime import datetime


def parse(dic, logger, **kwargs):
    send_time = int(dic.get('send_time', 28800))
    msg_time1 = dic.get("msgtime", 0)
    try:
        day = int(datetime.fromtimestamp(send_time).strftime('%Y%m%d'))
        msg_time = datetime.fromtimestamp(msg_time1 / 1000)
    except Exception as e:
        logger.error(traceback.format_exc())
        return []
    res_dic = dict(
        corp_id=dic.get("corp_id", ""),
        user_id=dic.get("user_id", ""),
        msg_id=dic.get("msg_id", ""),
        type=dic.get("type", ""),
        roomid=dic.get("roomid", ""),
        msgtime=msg_time,
        source=dic.get("source", ""),
        answer_qstr=dic.get("answer_qstr", ""),
        answer_matched_question=dic.get("answer_matched_question", ""),
        send_time=send_time,
        day=day,
    )
    res_dic['from']=dic.get("from", "")
    return [res_dic]
