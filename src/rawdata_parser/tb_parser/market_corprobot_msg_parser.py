import traceback
from datetime import datetime
import json

# ods.market_corprobot_message_all 弃用
def parse(dic, logger, **kwargs):
    tolist = dic.get('tolist', [])
    if not isinstance(tolist, list):
        logger.error("tolist type is not array, so drop this one data")
        logger.info(tolist)
        return []
    try:
        msgtime = dic.get('msgtime', 28800)
        day = int(dic.get('day', 19700101))
        # day = int(datetime.fromtimestamp(send_time).strftime('%Y%m%d'))
        content = json.dumps(json.loads(dic.get("content", '{}')), ensure_ascii=False)
    except Exception as e:
        logger.error(traceback.format_exc())
        day = 19700101
        msgtime = 28800000
        content = "{}"
    res_dic = dict(
        received_at=dic.get("received_at", ""),
        cost_of_get_answer=dic.get("cost_of_get_answer", 0),
        msg_unique=dic.get("msg_unique", ""),
        corp_id=dic.get("corpid", ""),
        msgtype=dic.get("msgtype", ""),
        msgid=dic.get("msgid", ""),
        msgtime=msgtime,
        action=dic.get("action", ""),
        tolist=tolist,
        roomid=dic.get("roomid", ""),
        content=content,
        sourcetype=dic.get("sourcetype", 0),
        platform=dic.get("platform", ""),
        channel=dic.get("channel", ""),
        grouptype=dic.get("grouptype", 0),
        answer_mode=dic.get("answer_mode", 0),
        answer_qstr=dic.get("answer_qstr", ""),
        answer_qid=dic.get("answer_qid", 0),
        answer_msgid=dic.get("answer_msgid", ""),
        answer_proba=float(dic.get("answer_proba", 0)),
        answer_matched_question_type=dic.get("answer_matched_question_type", ""),
        answer_matched_question_id=dic.get("answer_matched_question_id", ""),
        answer_matched_question_question=dic.get("answer_matched_question_question", ""),
        answer_matched_question_replies_id=dic.get("answer_matched_question_replies_id", ""),
        answer_matched_question_replies=dic.get("answer_matched_question_replies", ""),
        answer_delay=dic.get("answer_delay", 0),
        answer_time=dic.get("answer_time", ""),
        answer_qa_id=dic.get("answer_qa_id", ""),
        answer_no_reply_reason=dic.get("answer_no_reply_reason", 0),
        answer_no_reply_sub_reason=dic.get("answer_no_reply_sub_reason", 0),
        day=day,
    )
    res_dic['from'] = dic.get("from", "")
    return [res_dic]
