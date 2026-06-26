from datetime import datetime


def p1(dic):
    day = int(datetime.now().strftime("%Y%m%d"))
    receiver_state = dic.get('receiver_state', "")
    receiver_city = dic.get('receiver_city', "")
    shop_id1 = dic.get("shop_id", "")
    buyer_nick1 = dic.get("buyer_nick", "")
    if receiver_state in ('北京', '上海', '天津', '重庆'):
        tmp_list = []
        tmp_list.append(dict(shop_id=shop_id1, buyer_nick=buyer_nick1, label_name='address',
                             label_value=receiver_city, day=day))
        tmp_list.append(
            dict(shop_id=shop_id1, buyer_nick=buyer_nick1, label_name='province',
                 label_value=receiver_state, day=day))
        return tmp_list
    elif receiver_state in ('香港特别行政区', '澳门特别行政区'):
        tmp_list = []
        tmp_list.append(dict(shop_id=shop_id1, buyer_nick=buyer_nick1, label_name='address',
                             label_value=receiver_city[:4], day=day))
        tmp_list.append(
            dict(shop_id=shop_id1, buyer_nick=buyer_nick1, label_name='province',
                 label_value=receiver_state[:4], day=day))
        return tmp_list
    elif not receiver_state:
        tmp_list = []
        tmp_list.append(
            dict(shop_id=shop_id1, buyer_nick=buyer_nick1, label_name='address',
                 label_value=receiver_city, day=day))
        tmp_list.append(
            dict(shop_id=shop_id1, buyer_nick=buyer_nick1, label_name='province',
                 label_value=receiver_state, day=day))
        return tmp_list
    else:
        tmp_list = []
        tmp_list.append(dict(shop_id=shop_id1, buyer_nick=buyer_nick1, label_name='address',
                             label_value=receiver_state + '/' + receiver_city, day=day))
        tmp_list.append(
            dict(shop_id=shop_id1, buyer_nick=buyer_nick1, label_name='province',
                 label_value=receiver_state, day=day))
        return tmp_list


def parse(data, logger):
    res = p1(data)
    return res
