from datetime import datetime
import traceback


def parse(dic, logger):
    try:
        create_time = (dic.get("create_time", '2000-01-01 00:00:00'))
    except Exception as e:
        logger.info(str(e))
        logger.info(traceback.format_exc())
        return []
    res_dic = dict(
        shop_name=str(dic.get('shop_name', '')),
        level=str(dic.get('level', '')),
        account_limit=dic.get('account_limit', 0),
        expire_time=str(dic.get('expire_time', '')),
        after_sale_version=str(dic.get('after_sale_version', '')),
        features=str(dic.get('features', '')),
        category_alias=str(dic.get('category_alias', '')),
        data=str(dic.get('data', '')),
        create_time=create_time,
        modify_user=str(dic.get('modify_user', '')),
        day=int(create_time[0:10].replace("-", "")),
    )
    # print(res_dic)
    return [res_dic]
