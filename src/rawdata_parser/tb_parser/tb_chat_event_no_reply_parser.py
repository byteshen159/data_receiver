def parse(dic, logger):
    prob_b = dic.get('question_b', '')
    if not isinstance(prob_b, dict):
        prob_b = dict()
    try:
        time_str = (dic.get("create_time", '1970-01-01 00:00:00'))[:19]
    except Exception as e:
        print(e)
        return []
    # if log_msg_type != 'no_reply' filter it
    log_msg_type = dic.get('log_msg_type', '')
    if log_msg_type != 'no_reply':
        return []

    res_dic = dict(
        snick=str(dic.get('snick', '').replace('cntaobao', '')),
        cnick=str(dic.get('cnick', '').replace('cntaobao', '')),
        platform=str(dic.get('platform', '')),
        shop_id=str(dic.get('shop_id', '')),
        msg_id=str(dic.get('msgid', '')),
        msg_time=int(dic.get('msgtime', 0)),
        qa_id=str(dic.get('qa_id', '')),
        question_b_id=str(dic.get('question_b_id', '')),
        precise_intent_id=str(prob_b.get('precise_intent_id', '')),
        shop_question_id=str(dic.get('shop_question_id', '')),
        plat_goods_id=str(dic.get('plat_goods_id', '')),
        order_id=str(dic.get('order_id', '')),
        sale_status=int(dic.get('sale_status', -1)),
        reason=int(dic.get('reason', -1)),
        sub_reason=int(dic.get('sub_reason', -1)),
        create_time=time_str,
        properties=str(dic.get('properties', '')),
        day=int(time_str[0:10].replace('-', '')),
    )
    return [res_dic]
