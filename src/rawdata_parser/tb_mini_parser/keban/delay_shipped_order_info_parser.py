def parse(dic, logger):
    # "2020-10-22T21:21:55.233825142+08:00"
    try:
        created_at = dic.get("created_at", "").replace("T", " ").replace("+08:00", "")
        updated_at = dic.get("updated_at", "").replace("T", " ").replace("+08:00", "")
    except Exception as e:
        return []
    res_dic = dict(
        platform=dic.get("platform", ""),
        shop_id=dic.get("shop_id", ""),
        task_id=dic.get('task_id', ''),
        group_id=dic.get("group_id", ""),
        created_at=created_at,
        updated_at=updated_at,
        order_id=dic.get("order_id", ""),
        payment=int(float(dic.get("payment", "0")) * 100),
        buyer_nick=dic.get("buyer_id", ""),
        time=dic.get("time", ""),
        day=int(updated_at[0:10].replace("-", "")),
    )
    return [res_dic]
