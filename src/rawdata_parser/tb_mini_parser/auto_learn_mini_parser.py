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


def parse(dic,logger):
    try:
        ts = dic.get(TIME, TS_DEFAULT)
        res_dic = dict(
            shop_id=dic.get(SHOP_ID, STR_DEFAULT),
            platform=dic.get(PLATFORM, STR_DEFAULT),
            goods_id=dic.get(GOODS_ID, STR_DEFAULT),
            question_id=dic.get(QUESTION_ID, STR_DEFAULT),
            useless_reply=dic.get(USELESS_REPLY, STR_DEFAULT),
            time=ts,
            day=int(datetime.fromtimestamp(ts).astimezone().strftime("%Y%m%d"))
        )
        return [res_dic]
    except:
        return []