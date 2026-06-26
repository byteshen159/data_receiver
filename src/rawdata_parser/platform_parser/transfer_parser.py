from datetime import datetime
import traceback

def parse(dic, logger):
    try:
        if dic.get('date',0)==0:
            return []
        datetime_format = datetime.fromtimestamp(int(dic.get('date', 0))).strftime("%Y-%m-%d %H:%M:%S") 
    except Exception as e:
        logger.info(traceback.format_exc())
        return []
    res_dic = dict(
        id=str(dic.get('id', '')),
        shop_id=str(dic.get('shop_id', '')),
        status=dic.get('status', ''),
        type=dic.get('type', ''),
        platform=dic.get('platform', ''),
        source=dic.get('source', ''),
        buyer=dic.get('buyer', ''),
        real_buyer_nick=dic.get("real_buyer_nick", ""),
        from_seller=dic.get('from_seller', ''),
        to_seller=str(dic.get('to_seller', '')),
        datetime=datetime_format,
        failure_reason=dic.get('failure_reason', ''),
        extend=str(dic.get('extend', '')),
        qa_id=str(dic.get('qa_id', '')),#转接日志新增字段
        sub_type=int(dic.get('sub_type', 0)),#转接日志新增字段
        day=int(datetime_format[0:10].replace('-','')),
        assist_mark=bool(dic.get('assist_mark', False))
    )
    return [res_dic]