from datetime import datetime, timedelta


def parse(dic, logger):
    try:
        time_str = str(dic.get("modified", '')).replace("T", " ").replace("+08:00", "")[0:19]
        dt = datetime.strptime(time_str, '%Y-%m-%d %H:%M:%S')
        modified_str = dt.strftime('%Y-%m-%d %H:%M:%S')
    except Exception as e:
        return []
    tid = dic.get('tid', "")
    if tid == "":
        return []
    res_dic = dict(
        refund_id=str(dic.get("refund_id", '')),
        tid=str(dic.get("tid", '')),
        oid=str(dic.get("oid", '')),
        refund_fee=str(dic.get("refund_fee", '')),
        refund_phase=str(dic.get("refund_phase", '')),
        seller_nick=str(dic.get("seller_nick", '')),
        buyer_nick=str(dic.get("buyer_nick", '')),
        #新增脱敏字段real_buyer_nick 2022-08-04
        # by:yangboxiao@temptech.com
        real_buyer_nick=dic.get("real_buyer_nick", ""),
        modified=modified_str,
        payment=str(dic.get("payment", '')),
        bill_type=str(dic.get("bill_type", '')),
        channel=str(dic.get("channel", '')),
        day=int(modified_str[0:10].replace("-", ""))

    )

    return [res_dic]
