from datetime import datetime

SHOP_ID = "shop_id"
PLATFORM = "platform"
GOODS_ID = "goods_id"
QUESTION_ID = "question_id"
USELESS_REPLY = "useless_reply"
TIME = "timestamp"
DAY = "day"

STR_DEFAULT = ""
INT_DEFAULT = 0
TS_DEFAULT = 86400


def parse(dic, logger):
    try:
        try:
            time_str = datetime.fromtimestamp(dic.get(TIME, TS_DEFAULT)).strftime("%Y-%m-%d %H:%M:%S")
        except Exception as e:
            return []
        platform = dic.get(PLATFORM, STR_DEFAULT)
        if platform != 'jd':
            return []
        res_dic = dict(
            shop_id=dic.get(SHOP_ID, STR_DEFAULT),
            platform=platform,
            goods_id=dic.get(GOODS_ID, STR_DEFAULT),
            question_id=dic.get(QUESTION_ID, STR_DEFAULT),
            useless_reply=dic.get(USELESS_REPLY, STR_DEFAULT),
            time=time_str,
            day=int(time_str[0:10].replace("-", "")),
        )
        return [res_dic]
    except:
        return []