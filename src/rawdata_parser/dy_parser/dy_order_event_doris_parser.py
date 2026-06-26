# encoding:UTF-8
from datetime import datetime
import traceback
import json


def parse(dic, logger):
    platform_ext = dic.get('jdext', {})
    # 获取嵌套json字段
    if not isinstance(platform_ext, dict):
        platform_ext = dict()
    order_id = str(dic.get('order_id', ''))

    try:
        # 先临时采用os time
        updated_at_dt = datetime.fromtimestamp(dic.get("updated_at", 0))
        # updated_at_dt = datetime.now()
        created_at_dt = datetime.fromtimestamp(dic.get("created_at", 0))
    except Exception as e:
        logger.info(str(e))
        logger.info(traceback.format_exc())
        return []
    res_dic = dict(
        shop_id=str(dic.get('shop_id', '')),
        order_id=order_id,
        buyer_id=str(dic.get('buyer_id', '')),
        plat_goods_id=dic.get('item_ids', []),
        payment=int(float(dic.get("payment", 0)) * 100),
        created_at=created_at_dt.strftime("%Y-%m-%d %H:%M:%S.%f"),
        updated_at=updated_at_dt.strftime("%Y-%m-%d %H:%M:%S.%f"),
        status=str(dic.get('status', '')),
        status_v2=str(dic.get('status_v2', '')),
        origin_status=dic.get("origin_status", ""),
        buyer_open_uid=dic.get("buyer_open_uid", ""),
        real_buyer_nick=dic.get("real_buyer_nick", ""),
        seller_id=dic.get("seller_id", ""),
        original_order_id=dic.get("original_order_id", ""),
        platform=str(dic.get('platform', '')),
        day=int(updated_at_dt.strftime("%Y%m%d")),
        status_history=dic.get("status_history", {}),
        buyer_message=dic.get("buyer_message", ""),
        order_type=dic.get("order_type", ""),
        action_type=dic.get("action_type", ""),
        seller_memo=dic.get("seller_memo", ""),
        pay_type=dic.get("pay_type", ""),
        presale_info=dic.get("presale_info", {}),
        item_infos=dic.get("item_infos", {}),
        platform_ext=platform_ext,
        is_refunded=bool(dic.get("is_refunded", False)),
        modified_time=dic.get("modified_time", ""),
        seller_ext={},
        address=dic.get("address", ""),
        address_ext={},
        platform_other_ext={},
        logistics_info=dic.get("logistics_info", {}),
        refund_infos=dic.get("refund_infos", {}),
        sub_orders=dic.get("sub_orders", {}),
        gruop_info=dic.get("gruop_info", {})

    )

    return [res_dic]
