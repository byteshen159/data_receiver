
def parse(dic, logger):

    create_time = str(dic.get('created_time', ''))

    res_dic = dict(
        message_id=str(dic.get('message_id', '')),
        shop_id=str(dic.get('shop_id', '')),
        pin=str(dic.get('pin', '')),
        spin=str(dic.get('spin', '')),
        platform=str(dic.get('platform', '')),
        answer=str(dic.get('answer', '')),
        ctx_conds=str(dic.get('ctx_conds', '')),
        transfer=str(dic.get('transfer', '')),
        welcome_reply=str(dic.get('welcome_reply', '')),
        scene=str(dic.get('scene', '')),
        create_time=create_time,
        day=int(create_time[0:10].replace("-", "")),
    )
    return [res_dic]
