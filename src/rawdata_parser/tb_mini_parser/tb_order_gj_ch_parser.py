from datetime import datetime

TIME_FM = '%Y-%m-%d %H:%M:%S.%f'
TIME_FM_NO_DOT = '%Y-%m-%d %H:%M:%S'


# 时间格式化函数，去掉+8和T，考虑到+8
# 格式化分为带小数点和不带的
def time_format(time_str):
    standard_time_str = time_str.replace("T", " ").replace("+08:00", "")
    if '.' in standard_time_str:
        standard_time_str = standard_time_str[:26] if len(standard_time_str) > 26 else standard_time_str
        dt = datetime.strptime(standard_time_str, TIME_FM)
    else:
        dt = datetime.strptime(standard_time_str, TIME_FM_NO_DOT)
    return dt.strftime(TIME_FM)


def parse(dic, logger):
    # "2020-10-22T21:21:55.233825142+08:00"
    trade_dict = dic.get('trade', {})
    if not trade_dict:
        return []
    if trade_dict.get('seller_nick', '') != '顾家家居旗舰店':
        return []
    trade_status = str(trade_dict.get('status', ''))
    status = dic.get("status", "")
    # if dic.get("status", "") in ("TradeChanged", "TradeMemoModified", "TradeModifyAddress", "TradeModifyFee"):
    #     return []
    try:
        modified = trade_dict.get("modified", '1970-01-01 00:00:00.000')
        modified = time_format(modified)
        ts = int((datetime.strptime(modified, TIME_FM).timestamp()) * 1000000)
    except Exception as e:
        logger.info(str(e))
        logger.info("error data " + str(dic))
        return []

    res_dic = dict(
        buyer_nick=str(trade_dict.get('buyer_nick', '')),
        real_buyer_nick=str(trade_dict.get('real_buyer_nick', '')),
        iid=str(trade_dict.get('iid', '')),
        modified=ts,
        oid=str(trade_dict.get('oid', '')),
        payment=int(float(trade_dict.get('payment', 0)) * 100),
        post_fee=str(trade_dict.get('post_fee', '')),
        seller_nick=str(trade_dict.get('seller_nick', '')),
        status=status,
        trade_status=trade_status,
        store_code=str(trade_dict.get('store_code', '')),
        tid=str(trade_dict.get('tid', '')),
        type=str(trade_dict.get('type', '')),
        day=int(modified[0:10].replace("-", "")),
    )
    return [res_dic]
