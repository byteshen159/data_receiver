from datetime import datetime


def parse(dic, logger):
    # logger.info("parse in :::" + str(dic))
    try:
        time_str = (dic.get("create_time", '1970-01-01 00:00:00.000000'))
        create_time = datetime.strptime(time_str, '%Y-%m-%d %H:%M:%S.%f')
        day = int(create_time.strftime('%Y%m%d'))
    except Exception as e:
        print(e)
        return []

    res_dic = dict(
        day=int(dic.get('day', day)),
        operation=int(dic.get('operation', 0)),
        time_stamp=int(dic.get('time_stamp', 0)),
        corp_id=str(dic.get('corp_id', '')),
        user_id=str(dic.get('user_id', '')),
        account_nick=str(dic.get('account_nick', '')),
        mac_name=str(dic.get('mac_name', '')),
        mac_addr=str(dic.get('mac_addr', '')),
        client_version=str(dic.get('client_version', '')),
        work_mode=int(dic.get('work_mode', 0)),
        external_ip=str(dic.get('external_ip', '')),
        login_time=int(dic.get('login_time', 0)),
        extra_data=str(dic.get('extra_data', ''))
    )

    # logger.info("parse out :::" + str(res_dic))
    return [res_dic]