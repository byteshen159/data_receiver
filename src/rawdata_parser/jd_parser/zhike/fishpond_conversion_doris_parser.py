from datetime import datetime
import traceback


def parse(dic, logger):
    try:
        time_str = (dic.get("time", '1970-01-01 00:00:00'))
        time = datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S")
    except Exception as e:
        logger.error(e)
        logger.error(traceback.format_exc())
        return []
    res_dic = dict(
        shop_id=str(dic.get('shop_id', '')),
        platform=str(dic.get('platform', 'jd')),
        task_id=str(dic.get('task_id', '')),
        snick=str(dic.get('snick', '')),
        cnick=str(dic.get('cnick', '')),
        send_time=str(dic.get('send_time', '')),
        order_id=str(dic.get('order_id', '')),
        status=str(dic.get('status', '')),
        original_status=str(dic.get('original_status', '')),
        payment=float(dic.get('payment', '0')),
        time=time_str,
        day=int(time_str[0:10].replace("-", "")),
    )
    return [res_dic]
