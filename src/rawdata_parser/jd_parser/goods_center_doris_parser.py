import datetime
import time
import traceback


def parse(dic, logger):
    try:
        goods_data = dic.get('data', {})
        time_str = goods_data.get("update_time", "1970-01-01 00:00:00").replace("T", " ")[0:19]
        update_time = datetime.datetime.strptime(time_str, '%Y-%m-%d %H:%M:%S') + datetime.timedelta(hours=8)
        create_time_str = goods_data.get("create_time", "1970-01-01 00:00:00").replace("T", " ")[0:19]
        create_time = datetime.datetime.strptime(create_time_str, '%Y-%m-%d %H:%M:%S') + datetime.timedelta(hours=8)
        day = int(update_time.strftime("%Y%m%d"))
    except Exception as e:
        return []
    if day not in [int(datetime.datetime.now().strftime("%Y%m%d")),
                   int((datetime.datetime.now() + datetime.timedelta(days=-1)).strftime("%Y%m%d"))]:
        return []
    if goods_data == {}:
        return []
    relation_props_name = ''
    relation_props_value = ''
    if "relation_props" in goods_data.keys():
        relation_props_list = goods_data.get("relation_props")
        if type(relation_props_list) == list:
            for first_relation_props in relation_props_list:
                if first_relation_props.get("prop_name") == 'goods_category_id':
                    relation_props_name = first_relation_props.pop("prop_name")
                    relation_props_value = first_relation_props.pop("value")[0]
                    break
                else:
                    continue

    res_dic = dict(
        # action=str(dic.get("action", "")),
        # module=str(dic.get("module", "")),
        id=str(goods_data.get("id", "")),
        shop_id=str(goods_data.get("shop_id", "")),
        platform=str(goods_data.get("platform", "")),
        plat_goods_id=str(goods_data.get("plat_goods_id", "")),
        plat_goods_name=str(goods_data.get("plat_goods_name", "")),
        plat_goods_url=str(goods_data.get("plat_goods_url", "")),
        plat_goods_img=str(goods_data.get("plat_goods_img", "")),
        plat_sku_id=str(goods_data.get("plat_sku_id", "")),
        plat_sku_name=str(goods_data.get("plat_sku_name", "")),
        plat_sku_url=str(goods_data.get("plat_sku_url", "")),
        plat_sku_img=str(goods_data.get("plat_sku_img", "")),
        plat_cid=str(goods_data.get("plat_cid", "")),
        plat_sku_cid=str(goods_data.get("plat_sku_cid", "")),
        cid=str(goods_data.get("cid", "")),
        status=str(goods_data.get("status", "")),
        presale=str(goods_data.get("presale", "")),
        is_onsale=str(goods_data.get("is_onsale", "")),
        create_time=str(create_time),
        update_time=str(update_time),
        relation_props_name=relation_props_name,
        relation_props_value=relation_props_value,
        day=day
    )
    return [res_dic]
