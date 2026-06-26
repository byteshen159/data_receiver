import datetime
import traceback


def parse(dic, logger):
    #判断content是什么消息类型
    content = dic.get('content', {})
    if 'url' in content.keys():
        msg = str(content.get('url', ''))
    elif 'text' in content.keys():
        msg = str(content.get('text', ''))
    else:
        msg = ''

    ext = dic.get('ext', {})
    if 'keban_task_id' in ext.keys():
        keban_task_id = str(ext.get('keban_task_id', ''))
    else:
        keban_task_id = ''

    if 'answer_id' in ext.keys():
        answer_id = str(ext.get('answer_id', ''))
    else:
        answer_id = ''

    if 'question_b_id' in ext.keys():
        question_b_id = str(ext.get('question_b_id', ''))
    else:
        question_b_id = ''

    if 'standard_q' in ext.keys():
        standard_q = str(ext.get('standard_q', ''))
    else:
        standard_q = ''

    if 'order_id' in ext.keys():
        order_id = str(ext.get('order_id', ''))
    else:
        order_id = ''

    if 'reminder_task' in ext.keys():
        reminder_task = str(ext.get('reminder_task', ''))
    else:
        reminder_task = ''

    try:
        d = datetime.datetime.fromtimestamp(dic.get('timestampMilliSec', 946656000000) / 1000)
        create_time = d.strftime("%Y-%m-%d %H:%M:%S.%f")
    except Exception as e:
        logger.info(str(e))
        logger.info(traceback.format_exc())
        return []

    res_dic = dict(
        messsage_type=int(dic.get('messageType', 0)),
        plat_user_id=str(dic.get('sellerID', '')),
        snick=str(dic.get('sellerNick', '')),
        cnick=str(dic.get('buyerID', '')),
        create_time=create_time,
        msg_type=int(dic.get('contentType', 0)),
        msg=msg,
        plat_msg_id=str(dic.get('platMsgID', '')),
        send_failed_reason=int(dic.get('sendFailedReason', 0)),
        recv_source=int(dic.get('recvSource', 0)),
        sence_type=int(dic.get('senceType', 0)),
        keban_task_id=keban_task_id,
        answer_id=answer_id,
        question_b_id=question_b_id,
        standard_q=standard_q,
        order_id=order_id,
        reminder_task=reminder_task,
        day=int(create_time[0:10].replace("-", "")),
    )
    return [res_dic]