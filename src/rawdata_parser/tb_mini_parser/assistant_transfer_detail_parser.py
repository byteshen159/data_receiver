from datetime import datetime


def parse(dic,logger):
    no_reply_reason = dic.get('no_reply_reason', {})

    if not isinstance(no_reply_reason, dict):
        no_reply_reason = dict()

    try:
        time_str = (dic.get("create_time", '1970-01-01 00:00:00.000000'))
        create_time = datetime.strptime(time_str, '%Y-%m-%d %H:%M:%S.%f')
        day = int(create_time.strftime('%Y%m%d'))
    except Exception as e:
        print(e)
        return []

    res_dic = dict(
        shop_id=str(dic.get('shop_id', '')),
        snick=str(dic.get('snick', '').replace('cntaobao', '')),
        cnick=str(dic.get('cnick', '').replace('cntaobao', '')),
        real_buyer_nick=str(dic.get('real_buyer_nick', '').replace('cntaobao', '')),
        platform=str(dic.get('platform', '')),
        msg_id=str(dic.get('msg_id', '')),
        msg_time=int(dic.get('msg_time', '')),
        qa_id=str(dic.get('qa_id', '')),
        question_type=str(dic.get('question_type', '')),
        question_id=str(dic.get('question_id', '')),
        trans_scene=str(dic.get('trans_scene', '')),
        qstr=str(dic.get('qstr', '')),
        reply_str=str(dic.get('reply_str', '')),
        reason=int(no_reply_reason.get('reason', '')),
        sub_reason=int(no_reply_reason.get('sub_reason', '')),
        detail=int(no_reply_reason.get('detail', '')),
        create_time=create_time,
        day=day,
    )
    return [res_dic]
