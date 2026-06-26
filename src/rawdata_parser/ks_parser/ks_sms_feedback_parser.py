from datetime import datetime
import json


def parse(dic, logger):
    day_t1 = int((datetime.now()).strftime("%Y%m%d"))
    return [dict(
        day=day_t1,
        msg_id=dic.get("msg_id"),
        phone=dic.get("phone", ""),
        split_seq=dic.get("split_seq", 0),
        service=dic.get("service", ""),
        platform=dic.get("platform", ""),
        shop_id=dic.get("shop_id", ""),
        task_id=dic.get("task_id", ""),
        out_id=dic.get("out_id", ""),
        content=dic.get("content", ""),
        nick=dic.get("nick", ""),
        split_count=dic.get("split_count", 0),
        status=dic.get("status", 0),
        report_code=dic.get("report_code", ""),
        report_desc=dic.get("report_desc", ""),
        scene=dic.get("scene", ""),
        supplier_name=dic.get("supplier_name", ""),
        submit_ts=dic.get("submit_ts", 0),
        feedback_ts=dic.get("feedback_ts", 0),
        send_ts=dic.get("send_ts", 0),
        resource_consume=json.dumps(dic.get("resource_consume", "")),
    )]
