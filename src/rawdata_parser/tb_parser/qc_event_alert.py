import json


def parse(dic, logger):
    dialog_id = dic.get("dialog_id", "")
    if not dialog_id:
        return []
    try:
        # time_str = datetime.fromtimestamp(int(dic.get("msg_time", 0))).strftime("%Y-%m-%d %H:%M:%S")
        create_time = dic.get("create_time", "1970-01-01 00:00:00").replace("T", " ").replace("+08:00", "")
    except Exception as e:
        create_time = "1970-01-01 00:00:00"
    qc_alert_list = []

    tmp_dic = dict(
        shop_id=dic.get("mp_shop_id", ""),
        id=dic.get("id", ""),
        dialog_id=dic.get("dialog_id", ""),
        dialog_time=dic.get("dialog_time", "1970-01-01 00:00:00").replace("T", " ").replace("+08:00", ""),
        platform=dic.get("platform", ""),
        seller_nick=dic.get("seller_nick", ""),
        group=dic.get("group", ""),
        group_id=dic.get("group_id", ""),
        cnick=dic.get("cnick", ""),
        snick=dic.get("snick", ""),
        reason=dic.get("reason", ""),
        done=str(dic.get("done", "")),
        type=dic.get("type", -1),
        create_time=create_time,
        update_time=dic.get("update_time", "1970-01-01 00:00:00").replace("T", " ").replace("+08:00", ""),
        day=int(create_time[0:10].replace("-", ""))
    )
    qc_alert_list.append(tmp_dic)
    return qc_alert_list