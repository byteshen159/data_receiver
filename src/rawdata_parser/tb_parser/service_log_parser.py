from datetime import datetime
import traceback


def parse(dic,logger):
    try:
        # time_str = datetime.fromtimestamp(int(dic.get("msg_time", 0))).strftime("%Y-%m-%d %H:%M:%S")
        time_str = dic.get("create_time", "1970-01-01 00:00:00")
    except Exception as e:
        time_str = "1970-01-01 00:00:00"
        logger.info(traceback.format_exc())
    res_dic = dict(
        platform=dic.get("platform", ""),
        cnick=dic.get("cnick", ""),
        snick=dic.get("snick", ""),
        shop_id=dic.get("shop_id", ""),
        goods_id=dic.get("goods_id", ""),
        plat_goods_id=dic.get("plat_goods_id", ""),
        mp_category=dic.get("mp_category", ""),
        qid=dic.get("qid", ""),
        sid=dic.get("sid", ""),
        proba=float(dic.get("proba", 0)),
        client_mode=dic.get("client_mode", ""),
        auto_send_in_hybrid_mode=str(dic.get("auto_send_in_hybrid_mode", "")),
        auto_send_in_auto_mode=str(dic.get("auto_send_in_auto_mode", "")),
        qa_id=dic.get("qa_id", ""),
        msg_id=dic.get("msg_id", ""),
        msg_time=dic.get("msg_time", 0),
        answer_id=str(dic.get("answer_id", "")),
        version=dic.get("version", ""),
        hit=str(dic.get("hit", "")),
        replied=str(dic.get("replied", "")),
        properties=str(dic.get("properties", "")),
        day=int(time_str[0:10].replace("-", "")),
    )
    return [res_dic]
