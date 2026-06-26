from datetime import datetime
import traceback


def parse(dic, logger):
    act1 = dic.get('act', '')
    if act1 not in ('recv_msg', 'send_msg'):
        return []
    try:
        time_str = (dic.get("create_time", '2000-01-01 00:00:00.000000'))
        time1 = datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S.%f")
    except Exception as e:
        logger.error(e)
        logger.error(traceback.format_exc())
        return []
    snick1 = dic.get('snick', '').replace('cntaobao', '')
    sub_nick_list = snick1.split(':', 1)
    if len(sub_nick_list) > 1:
        sub_nick1 = sub_nick_list[1]
    else:
        sub_nick1 = ''

    if dic.get("real_buyer_nick", "") != '':
        buyer_nick = dic.get("real_buyer_nick", "")
    else:
        buyer_nick = dic.get("cnick", "")

    res_dic = dict(
        shop_id=dic.get('shop_id', ''),
        snick=snick1,
        sub_nick=sub_nick1,
        buyer_nick=str(buyer_nick).replace('cntaobao', ''),
        plat_goods_id=dic.get('plat_goods_id', ''),
        act='send' if act1 == 'send_msg' else 'consult',
        intent='',
        time=time1,
        day=int(time_str[0:10].replace("-", "")),
        one_id=str(dic.get("cnick", "")),
        real_buyer_nick=str(dic.get("real_buyer_nick", ""))
    )
    return [res_dic]

# if __name__ == '__main__':
#     act1 = 'recv_msg'
#     act = 'send' if act1 == 'send_msg' else 'consult'
#     print(act)