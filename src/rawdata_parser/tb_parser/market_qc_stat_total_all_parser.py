def parse(list_dic, logger, **kwargs):
    # logger.info(list_dic)

    if isinstance(list_dic, list):
        tmp_list = []
        for dic in list_dic:
            key1 = dic.get("key", "")
            if key1 not in ('customer_add', 'customer_deleted'):
                continue
            try:
                customer_total1 = -int(dic.get("value", 0)) if key1 == 'customer_deleted' else int(dic.get("value", 0))
            except Exception as e:
                continue
            res_dic = dict(
                corp_id=dic.get("subject_id", ""),
                user_id=dic.get("custom_dim_0", ""),
                customer_total=customer_total1,
            )

            tmp_list.append(res_dic)
    else:
        tmp_list = []
        key1 = list_dic.get("key", "")
        if key1 not in ('customer_add', 'customer_deleted'):
            return []
        try:
            customer_total1 = -int(list_dic.get("value", 0)) if key1 == 'customer_deleted' else int(
                list_dic.get("value", 0))
        except Exception as e:
            return []
        res_dic = dict(
            corp_id=list_dic.get("subject_id", ""),
            user_id=list_dic.get("custom_dim_0", ""),
            customer_total=customer_total1,
        )
        tmp_list.append(res_dic)

    return tmp_list
