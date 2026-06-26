from datetime import datetime
import traceback


def parse(dic, logger):
    act1 = dic.get('act', '')
    if act1 not in ('recv_msg', 'send_msg'):
        return []
    try:
        time_str = (dic.get("create_time", '1970-01-01 00:00:00'))
        time1 = datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S.%f")
    except Exception as e:
        logger.info(traceback.format_exc())
        return []
    snick1 = dic.get('snick', '').replace('cntaobao', '')
    sub_nick_list = snick1.split(':', 1)
    if len(sub_nick_list) > 1:
        sub_nick1 = sub_nick_list[1]
    else:
        sub_nick1 = ''
    intent1 = dic.get('precise_intent_id', '')
    if intent1:
        intent1 = intent1.replace('null', '')
    else:
        intent1 = ''
    res_dic = dict(
        shop_id=dic.get('shop_id', ''),
        snick=snick1,
        sub_nick=sub_nick1,
        buyer_nick=dic.get('cnick', '').replace('cntaobao', ''),
        plat_goods_id=dic.get('plat_goods_id', ''),
        act='send' if act1 == 'send_msg' else 'consult',
        intent=intent1,
        time=time1,
        day=int(time_str[0:10].replace("-", "")),
    )
    logger.info(res_dic)
    return [res_dic]
