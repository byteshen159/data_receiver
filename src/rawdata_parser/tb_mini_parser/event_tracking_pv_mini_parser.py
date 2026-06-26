from datetime import datetime


def parse(dic, logger):
    try:
        dic_data = dic.get('data', {})
        time_str = dic_data.get('time', '1970-01-01 00:00:00')
    except Exception as e:
        return []

    if not isinstance(dic_data, dict):
        return []
    res_dic = dict(
        shop_id=dic_data.get("shop_id", "0"),
        subnick=dic_data.get("subnick", ""),
        path=dic_data.get("path", ""),
        name=dic_data.get("name", ""),
        type=dic.get("type", ""),
        time=time_str,
        day=int(time_str[0:10].replace("-", "")),
    )
    return [res_dic]
