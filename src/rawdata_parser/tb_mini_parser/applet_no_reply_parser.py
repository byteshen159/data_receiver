from datetime import datetime
import time


def parse(dic,logger):

    try:
        time_str = (dic.get("date", 946656000))
        timeArray = time.localtime(time_str)
        time1 = time.strftime("%Y-%m-%d %H:%M:%S", timeArray)
    except Exception as e:
        return []

    res_dic = dict(
        # `id` String,`status` Int32,`platform` String,`type` Int32,`source` Int32,`buyer` String,`from_seller` String,`to_seller` String,`failure_reason` Int32,`extend` String,`day` Int32
        id=str(dic.get('id', '')),
        shop_id=str(dic.get('shop_id', '')),
        status=dic.get('status', ''),
        type=dic.get('type', ''),
        platform=dic.get('platform', ''),
        source=dic.get('source', ''),
        buyer=dic.get('buyer', ''),
        # 新增脱敏字段real_buyer_nick 2022-08-04
        # by:yangboxiao@temptech.com
        real_buyer_nick=dic.get("real_buyer_nick", ""),
        from_seller=dic.get('from_seller', ''),
        to_seller=str(dic.get('to_seller', '')),
        datetime=time1,
        failure_reason=dic.get('failure_reason', ''),
        extend=str(dic.get('extend', '')),
        day=int(time1[0:10].replace('-',''))
    )
    return [res_dic]
