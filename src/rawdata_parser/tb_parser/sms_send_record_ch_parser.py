from datetime import datetime
import json


def parse(dic, logger):
    time_stamp = dic.get("created_time", 0)
    day_t1 = int((datetime.now()).strftime("%Y%m%d"))

    contacts = dic.get("contacts", [])
    phone_list = []
    for contact in contacts:
        phone = contact.get("Phone","")
        phone_list.append(phone)

    return [dict(
        _id=str((dic.get("_id"))),
        service=dic.get("service", ""),
        platform=dic.get("platform", ""),
        shop_id=dic.get("shop_id", ""),
        task_id=dic.get("task_id", ""),
        out_id=dic.get("out_id", ""),
        contacts=json.dumps(dic.get("contacts", "")),
        phone=",".join(phone_list),
        content=dic.get("content", ""),
        status=dic.get("status", 0),
        status_desc=dic.get("status_desc", ""),
        created_time=time_stamp,
        day=day_t1
    )]
