from datetime import datetime, timedelta
import traceback
import json


def parse(dic, logger):
    try:
        dt = datetime.strptime(dic.get("send_time", "1970-01-01 00:00:00"),'%Y-%m-%d %H:%M:%S')
        day = int(dt.strftime('%Y%m%d'))
    except Exception as e:
        logger.info(e)
        logger.info(traceback.format_exc())
        return []
    res_dct = dict(
        platform=dic.get("platform", ""),
        task_id=dic.get("task_id", ""),
        status=dic.get("status", ""),
        reason=dic.get("reason", ""),
        shop_id=dic.get("shop_id", ""),
        send_time=dic.get("send_time", ""),
        buyer_nick=dic.get("buyer_nick", ""),
        sub_nick=dic.get("sub_nick", ""),
        day=day

    )
    return [res_dct]


# if __name__ == '__main__':
#     str1 = """{ "platform": "jd", "task_id": "6051675432cb4a0006fd46c7", "status": "fetched", "reason": "", "shop_id": "6020a9420fa81b000e463586", "send_time": "2021-03-17 15:26:41", "buyer_nick": "jd_6a00e6338a090", "sub_nick": "艾欧史密斯售前洋洋"}"""
#     d1=json.loads(str1)
#     print(parse(d1,None))