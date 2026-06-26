import traceback
from datetime import datetime


def parse(dic, logger, **kwargs):
    try:
        msg_time = datetime.fromtimestamp(dic.get('msg_time', 28800000) / 1000)
        received_at = datetime.fromtimestamp(dic.get('received_at', 28800))
        day = int(dic.get("day", 19700101))
    except Exception as e:
        logger.error(traceback.format_exc())
        return []
    res_dic = dict(
        user_id=dic.get("user_id", ""),
        cid=dic.get("cid", ""),
        is_group=dic.get("is_group", -1),
        corp_id=dic.get("corp_id", ""),
        pin=dic.get("pin", ""),
        msg_id=dic.get("msg_id", ""),
        content=dic.get("content", ""),
        received_at=received_at,
        cost_of_get_answer=dic.get("cost_of_get_answer", -1),
        msg_unique=dic.get("msg_unique", ""),
        answer_mode=dic.get("answer_mode", -1),
        answer_qstr=dic.get("answer_qstr", ""),
        answer_qid=dic.get("answer_qid", -1),
        answer_msgid=dic.get("answer_msgid", ""),
        answer_proba=float(dic.get("answer_proba", 0)),
        answer_matched_question_type=dic.get("answer_matched_question_type", ""),
        answer_matched_question_id=dic.get("answer_matched_question_id", ""),
        answer_matched_question_question=dic.get("answer_matched_question_question", ""),
        answer_matched_question_replies_id=dic.get("answer_matched_question_replies_id", ""),
        answer_matched_question_replies=dic.get("answer_matched_question_replies", ""),
        answer_delay=dic.get("answer_delay", -1),
        answer_time=dic.get("answer_time", ""),
        answer_qa_id=dic.get("answer_qa_id", ""),
        answer=dic.get("answer", ""),
        answer_no_reply_reason=dic.get("answer_no_reply_reason", -1),
        answer_no_reply_sub_reason=dic.get("answer_no_reply_sub_reason", -1),
        err_msg=dic.get("err_msg", ""),
        msg_time=msg_time,
        work_mode=dic.get("work_mode", -1),
        day=day,
    )
    return [res_dic]
