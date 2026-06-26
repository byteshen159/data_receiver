from datetime import datetime
import traceback
def parse(dic, logger):
    try:
        time_str = (dic.get("create_time", '1970-01-01 00:00:00.000000'))
        create_time = datetime.strptime(time_str, '%Y-%m-%d %H:%M:%S.%f')
        day = int(create_time.strftime('%Y%m%d'))
    except Exception as e:
        logger.info(traceback.format_exc())
        return []
    log_msg_type = dic.get('log_msg_type', '')
    in_condition_reply = str(dic.get('in_condition_reply', ''))
    if log_msg_type != 'no_reply' or in_condition_reply != 'True':
        logger.info(in_condition_reply)
        return []
    #过滤question_b_shop_answer数据，此数据为2.0数据
    matched_question_type = str(dic.get('matched_question_type', ''))
    if matched_question_type == 'question_b_shop_answer':
        return []
    res_dic = dict(
        shop_id=str(dic.get('shop_id', '')),
        snick=str(dic.get('snick', '').replace('cntaobao', '')),
        cnick=str(dic.get('cnick', '').replace('cntaobao', '')),
        qa_id=str(dic.get('qa_id', '')),
        order_id=str(dic.get('order_id', '')),
        plat_goods_id=str(dic.get('plat_goods_id', '')),
        question_b_id=str(dic.get('question_b_id', '')),
        precise_intent_id=str(dic.get('precise_intent_id', '')),
        shop_question_id=str(dic.get('shop_question_id', '')),
        matched_question_type=matched_question_type,
        log_msg_type='no_reply',
        platform=str(dic.get('platform', '')),
        msgid=str(dic.get('msgid', '')),
        msgtime=int(dic.get('msgtime', 0)),
        sale_status=int(dic.get('sale_status', -1)),
        no_reply_reason_v2=int(dic.get('no_reply_reason_v2', -1)),
        no_reply_sub_reason_v2=int(dic.get('no_reply_sub_reason_v2', -1)),
        no_reply_reason_detail_v2=int(dic.get('no_reply_reason_detail_v2', -1)),
        create_time=create_time,
        day=day,
        msg=str(dic.get('msg', '')),
        keywords=str(dic.get('keywords', ''))
    )
    return [res_dic]