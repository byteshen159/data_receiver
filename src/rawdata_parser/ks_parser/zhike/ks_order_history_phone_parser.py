from datetime import datetime


def parse(dic, logger):
    day_t1 = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    tbext = dic.get('tbext', '')
    receiver = tbext.get('Receiver', '')
    if receiver == '':
        receiver = {
            "Name": "",
            "Phone": ""
        }
    shop_id = str(dic.get('shop_id', ''))
    buyernick = str(dic.get('buyer_id', ''))
    if buyernick == '': buyernick = receiver.get('Name', '')
    phone = receiver.get('Phone', '')
    if shop_id == '' or buyernick == '' or phone == '': return []
    res_dic = dict(
        shop_id=shop_id,
        buyer_nick=buyernick,
        phone=phone,
        update_time=day_t1
    )
    return [res_dic]
