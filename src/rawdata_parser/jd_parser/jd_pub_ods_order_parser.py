# coding=utf-8
from datetime import datetime
import traceback


def parse(dic, logger):
    # 获取嵌套json字段
    jdext = dic.get('jdext', {})
    items_sku_ids = []
    items_sku_names = []
    items_counts = []
    receiver = jdext.get('receiver', {})
    try:
        update_time_datetime = datetime.fromtimestamp(dic.get("updated_at", 0))
        items = dic.get("jdext", {}).get("items", [])
        for item in items:
            items_sku_ids.append(item.get("sku_id", ""))
            items_sku_names.append(item.get("sku_name", ""))
            items_counts.append(item.get("count", 0))
    except Exception as e:
        logger.info(str(e))
        logger.info(traceback.format_exc())
        return []
    res_dic = dict(
        platform=str(dic.get('platform', '')),
        shop_id=str(dic.get('shop_id', '')),
        order_id=str(dic.get('order_id', '')),
        buyer_id=str(dic.get('buyer_id', '')).replace("cnjd", ""),
        status=dic.get("status", ""),
        payment=int(dic.get("payment", 0) * 100),
        address=str(dic.get("address", "")),
        created_at=dic.get('created_at', 0),
        updated_at=dic.get('updated_at', 0),
        state_desc=dic.get('state_desc', ''),
        item_ids=dic.get('item_ids', []),
        items_sku_id=items_sku_ids,
        items_sku_name=items_sku_names,
        items_count=items_counts,
        time=update_time_datetime,
        receiver_name=receiver.get('name', ''),
        receiver_phone=receiver.get('phone', ''),
        day=int(update_time_datetime.strftime("%Y%m%d"))
    )
    return [res_dic]
