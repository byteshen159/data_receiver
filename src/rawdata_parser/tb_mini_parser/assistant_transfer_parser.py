import traceback
from datetime import datetime


def parse(dic, logger, **kwargs):
    try:
        msgtime = dic.get('msgtime', 28800)
        msg_data_time = datetime.fromtimestamp(msgtime)
        day = int(msg_data_time.strftime('%Y%m%d'))
    except Exception as e:
        logger.error(traceback.format_exc())
        return []
    res_dic = dict(
        platform=dic.get("platform", ""),
        shop_id=dic.get("shop_id", ""),
        snick=dic.get("snick", "").replace("cntaobao",""),
        cnick=dic.get("cnick", "").replace("cntaobao",""),
        # 新增脱敏字段real_buyer_nick 2022-08-04
        # by:yangboxiao@temptech.com
        real_buyer_nick=dic.get("real_buyer_nick", "").replace("cntaobao",""),
        msgid=dic.get("msgid", ""),
        msgtime=msg_data_time,
        order_id=dic.get("order_id", ""),
        qa_id=dic.get("qa_id", ""),
        transfer_state=dic.get("transfer_state", ""),
        create_time=dic.get("create_time", ""),
        log_msg_type=dic.get("log_msg_type", ""),
        plat_goods_id=dic.get("plat_goods_id", ""),
        sale_status=dic.get("sale_status", 0),
        shop_question_id=dic.get("shop_question_id", ""),
        question_b_id=dic.get("question_b_id", ""),
        precise_intent_id=dic.get("precise_intent_id", ""),
        matched_question_type=dic.get("matched_question_type", ""),
        day=day
    )
    return [res_dic]
