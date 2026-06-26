import traceback
from datetime import datetime
import json


# ods.market_corprobot_message_all 弃用
def parse(dic, logger, **kwargs):
    try:
        msg_time = dic.get('msg_time', 28800)
        day = int(dic.get('day', 19700101))
    except Exception as e:
        logger.error(traceback.format_exc())
        day = 19700101
    res_dic = dict(
        user_id=dic.get("user_id", ""),
        user_nick=dic.get("user_nick", ""),
        cid=dic.get("cid", ""),
        is_group=dic.get("is_group", 0),
        received_at=dic.get("received_at", ""),
        corp_id=dic.get("corp_id", ""),
        msg_time=msg_time,
        pin=dic.get("pin", ""),
        msg_unique=dic.get("msg_unique", ""),
        answer=dic.get("answer", ""),
        stage=dic.get("stage", -1),
        auto=dic.get("auto", -1),
        answer_tag=dic.get("answer_tag", -1),

        answer_content_type=int(dic.get("answer_content_type", -2)),
        qm_user_id=str(dic.get("qm_user_id", "")),
        sender_qm_user_id=str(dic.get("sender_qm_user_id", "")),
        sender_nick=str(dic.get("sender_nick", "")),
        pin_qm_user_id=str(dic.get("pin_qm_user_id", "")),
        day=day,
    )
    return [res_dic]
