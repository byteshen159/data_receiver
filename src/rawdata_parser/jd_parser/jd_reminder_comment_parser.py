from datetime import datetime


def parse(dic, logger):
    try:
        time_str = (dic.get("created", '1970-01-01 00:00:00'))
        create_time = datetime.strptime(time_str, '%Y-%m-%d %H:%M:%S')
        day = int(create_time.strftime('%Y%m%d'))
    except Exception as e:
        logger.info(e)
        return []

    res_dic = dict(
        platform=str(dic.get('platform', '')),
        shop_id=str(dic.get('shop_id', '')),
        trade_id=str(dic.get('trade_id', '')),
        role=str(dic.get('role', '')),
        rate=int(dic.get('rate', 1)),
        result=str(dic.get('result', '')),
        buyer_nick=str(dic.get('nick', '')),
        rated_nick=str(dic.get('rated_nick', '')),
        content=str(dic.get('content', '')),
        valid_score=dic.get('valid_score', 'false'),
        create_time=str(dic.get('created', '')),
        item_price=str(dic.get('item_price', '')),
        item_title=str(dic.get('item_title', '')),
        num_d=str(dic.get('num_d', '')),
        tid=str(dic.get('tid', '')),
        is_valid=dic.get('is_valid', 'false'),
        day=day
    )

    return [res_dic]
