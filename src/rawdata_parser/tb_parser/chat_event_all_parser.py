import traceback
from datetime import datetime


def check_is_identified(dic, question_b):
    if question_b:
        qid = question_b.get('qid', 0)
        proba = float(question_b.get('proba', 0))
        if qid == 0 or proba < 0.5:
            return 0
        else:
            return 1
    if dic.get('intent') and isinstance(dic.get('intent'), list):
        intent = dic.get('intent')
        if len(intent) > 1:
            if intent[0][0] == 0 or intent[0][1] < 0.5:
                return 0
            else:
                return 1
    return 0


def parse(dic, logger):
    question_b = dic.get('question_b', {})
    if not isinstance(question_b, dict):
        question_b = dict()

    try:
        is_identified = check_is_identified(dic, question_b)
    except Exception as e:
        logger.info(traceback.format_exc())
        is_identified = 0
    if dic.get('shop_question', {}):
        shop_question_id = dic.get('shop_question', {}).get('id', '')
        shop_question_type = dic.get('shop_question', {}).get('type', '')
    elif dic.get('shop_question_id', ''):
        shop_question_id = dic.get('shop_question_id', '')
        shop_question_type = ''
    else:
        shop_question_id = ''
        shop_question_type = ''
    try:
        time_str = (dic.get("create_time", '1970-01-01 00:00:00'))
        if time_str == "":
            time_str = datetime.now().strftime("%Y-%m-%d %H:%m:%d")
    except Exception as e:
        logger.info(traceback.format_exc())
        return []
    # if log_msg_type='no_reply' filter it ,this is no reply log
    log_msg_type = dic.get('log_msg_type', '')
    if log_msg_type and log_msg_type == 'no_reply':
        return []
    res_dic = dict(
        snick=str(dic.get('snick', '').replace('cntaobao', '')),
        shop_id=str(dic.get('shop_id', '')),
        cnick=str(dic.get('cnick', '').replace('cntaobao', '')),
        msg=str(dic.get('msg', '')),
        act=str(dic.get('act', '')),
        mode=str(dic.get('mode', '')),
        msg_time=dic.get('msg_time', 0),
        mp_category=str(dic.get('mp_category', '')),
        platform=str(dic.get('platform', '')),
        mp_version=str(dic.get('mp_version', '')),
        qa_id=str(dic.get('qa_id', '')),
        is_identified=is_identified,
        plat_goods_id=str(dic.get('plat_goods_id', '')),
        shop_question_type=shop_question_type,
        shop_question_id=shop_question_id,
        question_b_qid=str(question_b.get('qid', '')),
        question_b_proba=str(question_b.get('proba', '')),
        question_b_standard_q=str(question_b.get('standard_q', '')),
        intent=str(dic.get('intent', '')),
        current_sale_stage=str(dic.get('current_sale_stage', '')),
        is_robot_answer=1 if dic.get('robot_answer', '') else 0,
        create_time=time_str,
        answer_id=str(dic.get('answer_id', '')),
        answer_explain=str(dic.get('answer_explain', '')),
        question_b_id=str(dic.get('question_b_id', '')),
        remind_answer=str(dic.get('remind_answer', '')),
        msg_id=str(dic.get('msgid', '')),
        task_id=str(dic.get('task_id', '')),
        answer_source=str(dic.get('answer_source', '')),
        send_msg_from=str(dic.get('send_msg_from', '')),
        nick=str(dic.get('nick', '')),
        checked_order_mark=str(dic.get('checked_order_mark', '')),
        is_precise_intent=str(question_b.get('is_precise_intent', '')),
        precise_intent_id=str(question_b.get('precise_intent_id', '')),
        precise_intent_standard_q=str(question_b.get('precise_intent_standard_q', '')),
        employee_name=str(dic.get('employee_name', '')),
        question_type=dic.get('question_type', -1),
        shop_name=str(dic.get('snick', '').split(':', 1)[0].replace('cntaobao', '')),
        pic_url=str(dic.get('pic_url', '')),
        day=int(time_str[0:10].replace("-", "")),
    )
    return [res_dic]
