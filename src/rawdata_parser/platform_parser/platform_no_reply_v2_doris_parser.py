from datetime import datetime
import traceback


def parse(dic, logger):
    try:
        create_time_str = (dic.get("create_time", ''))
        platform = dic.get('platform', '')
        if create_time_str == '' or platform == '':
            return []
        create_time = datetime.strptime(create_time_str, '%Y-%m-%d %H:%M:%S.%f')
        day = int(create_time.strftime('%Y%m%d'))
    except Exception as e:
        logger.info(e)
        logger.info(traceback.format_exc())
        return []

    log_msg_type = dic.get('log_msg_type', '')
    in_condition_reply = str(dic.get('in_condition_reply', ''))
    if log_msg_type != 'no_reply' or in_condition_reply != 'True':
        return []

    res_dic = dict(
        shop_id=dic.get('shop_id', ''),
        snick=dic.get('snick', ''),
        cnick=dic.get('cnick', ''),
        qa_id=str(dic.get('qa_id', '')),
        order_id=dic.get('order_id', ''),
        plat_goods_id=str(dic.get('plat_goods_id', '')),
        question_b_id=str(dic.get('question_b_id', '')),
        question_b_standard_q=str(dic.get('question_b_standard_q', '')),
        real_buyer_nick=dic.get('real_buyer_nick', ''),
        precise_intent_id=str(dic.get('precise_intent_id', '')),
        shop_question_id=str(dic.get('shop_question_id', '')),
        matched_question_type=str(dic.get('matched_question_type', '')),
        log_msg_type='no_reply',
        platform=platform,
        msgid=dic.get('msgid', ''),
        msgtime=int(dic.get('msgtime', 0)),
        sale_status=int(dic.get('sale_status', -1)),
        no_reply_reason_v2=int(dic.get('no_reply_reason_v2', -1)),
        no_reply_sub_reason_v2=int(dic.get('no_reply_sub_reason_v2', -1)),
        no_reply_reason_detail_v2=int(dic.get('no_reply_reason_detail_v2', -1)),
        create_time=create_time_str,
        day=day,
        msg=dic.get('msg', ''),
        keywords=dic.get('keywords', '')
    )
    return [res_dic]
