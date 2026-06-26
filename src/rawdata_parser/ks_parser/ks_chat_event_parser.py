from datetime import datetime


def parse(dic, logger):
    act = dic.get('act', '')
    if act not in ('recv_msg', 'send_msg'):
        return []
    try:
        time_str = (dic.get("create_time", '1970-01-01 00:00:00.000000'))
        time = datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S.%f")
    except Exception as e:
        return []
    snick = dic.get('snick', '')
    sub_nick_list = snick.split(':', 1)
    if len(sub_nick_list) > 1:
        sub_nick = sub_nick_list[1]
    else:
        sub_nick = ''
    buyer_nick = ''
    if dic.get('platform_cnick'):
        buyer_nick = dic.get('platform_cnick')
    else:
        buyer_nick = dic.get('cnick')

    res_dic = dict(
        shop_id=dic.get('shop_id', ''),
        snick=snick,
        sub_nick=sub_nick,
        buyer_nick=buyer_nick,
        plat_goods_id=dic.get('plat_goods_id', ''),
        act='send' if act == 'send_msg' else 'consult',
        intent='',
        time=time,
        day=int(time_str[0:10].replace("-", "")),
    )
    return [res_dic]