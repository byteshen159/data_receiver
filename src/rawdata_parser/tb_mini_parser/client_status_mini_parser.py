from datetime import datetime


def parse(dic, logger):
    try:

        time_str = dic.get('time', '1970-01-01 00:00:00')
    except Exception as e:
        return []
    if not isinstance(dic, dict):
        return []
    shop_id = dic.get("shopid", "")
    if shop_id == '':
        return []
    res_dic = dict(
        shop_id=dic.get("shopid", ""),
        spin=dic.get("spin", ""),
        sign=dic.get("sign", ""),
        plat_id=dic.get("platid", ""),
        robot_mode=dic.get("robot_mode", ""),
        version=dic.get("version", ""),
        plat_status=dic.get("platstatus", ""),
        hangup=dic.get("hangup", ""),
        create_time=dic.get('time', '1970-01-01 00:00:00'),
        day=int(time_str[0:10].replace("-", ""))
    )
    return [res_dic]
