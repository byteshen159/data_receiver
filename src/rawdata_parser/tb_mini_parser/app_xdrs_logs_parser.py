from datetime import datetime, timedelta
import traceback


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
    transfer = dic.get('transfer', '')
    if not isinstance(transfer, dict):
        transfer = dict()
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
        time_str = (dic.get("create_time", '1970-01-01 00:00:00.000000'))
        create_time = datetime.strptime(time_str, '%Y-%m-%d %H:%M:%S.%f')
    except Exception as e:
        logger.info(traceback.format_exc())
        return []
    day1 = int(time_str[0:10].replace("-", ""))
    # 过滤掉历史消息，防止分区被写爆
    if day1 not in [int(datetime.now().strftime("%Y%m%d")),
                   int((datetime.now() + timedelta(days=-1)).strftime("%Y%m%d"))]:
        return []

    tmp_snick = str(dic.get('snick', ''))
    # 过滤掉测试cnick数据
    tmp_cnick = str(dic.get('cnick', ''))
    for x in ('comtempSearch', 'comxdAnonymousCustomer', 'comtemp'):
        if x in tmp_cnick:
            return []
    # 主账号，如果没有冒号，则加入相同的名字，例如cntaobao美的旗舰店，则变更为cntaobao美的旗舰店:美的旗舰店
    res_snick = tmp_snick if ':' in tmp_snick or tmp_snick == '' \
        else tmp_snick + ':' + tmp_snick.replace("cntaobao", "")
    # 如果是未回复日志，则过滤掉
    log_msg_type = dic.get('log_msg_type', '')
    if log_msg_type == 'no_reply':
        return []
    res_dic = dict(
        snick=res_snick,
        shop_id=str(dic.get('shop_id', '')),
        cnick=tmp_cnick,
        msg=str(dic.get('msg', '')),
        act=str(dic.get('act', '')),
        mode=str(dic.get('mode', '')),
        # 由于clickhouse_driver包对超出限制的DateTime类型进行表插入操作会报错，此处统一改为已经进行处理过的create_time
        # 将客户端时间换为服务器时间(客户端时间为msg_time,服务器时间为create_time)
        msg_time=dic.get('msg_time', 0),
        mp_category=str(dic.get('mp_category', '')),
        platform=str(dic.get('platform', '')),
        mp_version=int(dic.get('mp_version', 0)),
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
        is_robot_answer=str(1 if dic.get('robot_answer', '') else 0),  # 新增字段
        robot_answer=str(dic.get('robot_answer', '')),
        robot_answer_pics=str(dic.get('robot_answer_pics', '')),
        create_time=create_time,
        answer_id=str(dic.get('answer_id', '')),
        answer_explain=str(dic.get('answer_explain', '')),
        question_b_id=str(dic.get('question_b_id', '')),
        remind_answer=str(dic.get('remind_answer', '')),
        msg_id=str(dic.get('msgid', '')),
        task_id=str(dic.get('task_id', '')),
        answer_source=str(dic.get('answer_source', '')),  # 新增字段
        send_msg_from=int(dic.get('send_msg_from', 0)),  # 平台差异风险字段暂不修改数据类型
        ms_msg_time=int(dic.get('ms_msg_time', 0)),
        transfer_from=str(transfer.get('from', '')),
        transfer_to=str(transfer.get('to', '')),
        transfer_type=str(transfer.get('transfer_type', '')),
        checked_order_mark=str(dic.get('checked_order_mark', '')),  # 新增字段
        is_precise_intent=str(question_b.get('is_precise_intent', '')),  # 新增字段
        precise_intent_id=str(question_b.get('precise_intent_id', '')),
        precise_intent_standard_q=str(question_b.get('precise_intent_standard_q', '')),
        employee_name=str(dic.get('employee_name', '')),  # 新增字段
        question_type=int(dic.get('question_type', 0)),  # 注意平台差异性性
        pic_url=str(dic.get('pic_url', '')),  # 新增字段
        day=day1,
        # 新增字段2023-09-12
        # byyangboxiao@temptech.com
        real_buyer_nick=str(dic.get('real_buyer_nick', '').replace('cntaobao', '')),  # 平台差异性
        platform_cnick=str(dic.get('platform_cnick', '')),  # 新增字段
        msg_scenes_source=str(dic.get('msg_scenes_source', '')),
        msg_content_type=str(dic.get('msg_content_type', '')),
        robot_assist=str(dic.get('robot_assist', '')),  # 新增字段
        robot_status=str(dic.get('robot_status', '')),  # 新增字段
        cond_answer_id=str(dic.get('cond_answer_id', '')),
        msg_type=str(dic.get("msg_type", "")),  # 新增字段
        trace_id=str(dic.get('trace_id', '')),
        no_reply_reason=int(dic.get("no_reply_reason", -1)),
        no_reply_sub_reason=int(dic.get("no_reply_sub_reason", -1)),
        plat_session_id=str(dic.get("plat_session_id", '')), # 转接日志新增字段
        app=str(dic.get("app", '')), # 机器人新范式标识
        custom_data = str(dic.get("custom_data",'')) # 毕昇引擎自定义字段
    )
    return [res_dic]
