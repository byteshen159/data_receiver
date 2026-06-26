# coding:utf-8
from datetime import datetime,timedelta


def parse(dic, logger):
    try:
        time_str = datetime.fromtimestamp(dic.get("updated_at", 0)).strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        return []
    plat_goods_id_tmp = dic.get('item_ids', [])
    # 推送了历史消息过滤掉
    if int(time_str[0:10].replace("-", "")) not in [int(datetime.now().strftime("%Y%m%d")),
                                                    int((datetime.now() + timedelta(days=-1)).strftime("%Y%m%d"))]:
        return []
    if not isinstance(plat_goods_id_tmp, list):
        return []
    res_dic = dict(
        order_id=dic.get("order_id", ""),
        shop_id=dic.get("shop_id", ""),
        buyer_nick=dic.get("buyer_id", ""),
        #新增脱敏字段real_buyer_nick 2022-08-04
        # by:yangboxiao@temptech.com
        real_buyer_nick=dic.get("real_buyer_nick", ""),
        payment=float(dic.get("payment", "0")),
        status=dic.get("status", ""),
        time=dic.get("updated_at", 0),
        plat_goods_ids=dic.get('item_ids', []),
        step_trade_status=dic.get('step_trade_status', ''),
        step_paid_fee=float(dic.get('step_paid_fee', 0)),
        day=int(time_str[0:10].replace("-", "")),
    )
    return [res_dic]
