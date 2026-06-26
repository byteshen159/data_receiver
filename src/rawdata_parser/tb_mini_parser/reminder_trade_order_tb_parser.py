# coding:utf-8
from datetime import datetime, timedelta
import json


# 原始订单json 展平。
def original_order_trans(arr):
    original_order_dic = {}
    if len(arr) > 0:
        original_order_adjust_fee = []
        original_order_buyer_rate = []
        original_order_cid_id = []
        original_order_discount_fee = []
        original_order_is_daixiao = []
        original_order_is_oversold = []
        original_order_nr_outer_iid = []
        original_order_num = []
        original_order_num_iid = []
        original_order_oid = []
        original_order_oid_str = []
        original_order_order_from = []
        original_order_outer_iid = []
        original_order_outer_sku_id = []
        original_order_payment = []
        original_order_pic_path = []
        original_order_price = []
        original_order_refund_status = []
        original_order_seller_rate = []
        original_order_seller_type = []
        original_order_sku_id = []
        original_order_sku_properties_name = []
        original_order_snapshot_url = []
        original_order_status = []
        original_order_store_code = []
        original_order_title = []
        original_order_total_fee = []
        original_order_logistics_company = []
        for item in arr:
            original_order_adjust_fee.append(item.get("adjust_fee", ''))
            original_order_buyer_rate.append(str(item.get("buyer_rate", '')))
            original_order_cid_id.append(str(item.get("cid", '')))
            original_order_discount_fee.append(str(item.get("discount_fee", '')))
            original_order_is_daixiao.append(str(item.get("is_daixiao", "")))
            original_order_is_oversold.append(str(item.get("is_oversold", "")))
            original_order_nr_outer_iid.append(str(item.get("nr_outer_iid", "")))
            original_order_num.append(item.get("num", 0))
            original_order_num_iid.append(str(item.get("num_iid", "")))
            original_order_oid.append(str(item.get("oid", "")))
            original_order_oid_str.append(str(item.get("oid_str", "")))
            original_order_order_from.append(str(item.get("order_from", "")))
            original_order_outer_iid.append(str(item.get("outer_iid", "")))
            original_order_outer_sku_id.append(str(item.get("outer_sku_id", "")))
            original_order_payment.append(str(item.get("payment", "")))
            original_order_pic_path.append(str(item.get("pic_path", "")))
            original_order_price.append(str(item.get("price", "")))
            original_order_refund_status.append(str(item.get("refund_status", "")))
            original_order_seller_rate.append(str(item.get("seller_rate", "")))
            original_order_seller_type.append(str(item.get("seller_type", "")))
            original_order_sku_id.append(str(item.get("sku_id", "")))
            original_order_sku_properties_name.append(str(item.get("sku_properties_name", "")))
            original_order_snapshot_url.append(str(item.get("snapshot_url", "")))
            original_order_status.append(str(item.get("status", "")))
            original_order_store_code.append(str(item.get("store_code", "")))
            original_order_title.append(str(item.get("title", "")))
            original_order_total_fee.append(str(item.get("total_fee", "")))
            original_order_logistics_company.append(str(item.get("logistics_company", "")))
        original_order_dic["original_order_adjust_fee_arr"] = original_order_adjust_fee
        original_order_dic["original_order_buyer_rate_arr"] = original_order_buyer_rate
        original_order_dic["original_order_cid_id_arr"] = original_order_cid_id
        original_order_dic["original_order_discount_fee_arr"] = original_order_discount_fee
        original_order_dic["original_order_is_daixiao_arr"] = original_order_is_daixiao
        original_order_dic["original_order_is_oversold_arr"] = original_order_is_oversold
        original_order_dic["original_order_nr_outer_iid_arr"] = original_order_nr_outer_iid
        original_order_dic["original_order_num_arr"] = original_order_num
        original_order_dic["original_order_num_iid_arr"] = original_order_num_iid
        original_order_dic["original_order_oid_arr"] = original_order_oid
        original_order_dic["original_order_oid_str_arr"] = original_order_oid_str
        original_order_dic["original_order_order_from_arr"] = original_order_order_from
        original_order_dic["original_order_outer_iid_arr"] = original_order_outer_iid
        original_order_dic["original_order_outer_sku_id_arr"] = original_order_outer_sku_id
        original_order_dic["original_order_payment_arr"] = original_order_payment
        original_order_dic["original_order_pic_path_arr"] = original_order_pic_path
        original_order_dic["original_order_price_arr"] = original_order_price
        original_order_dic["original_order_refund_status_arr"] = original_order_refund_status
        original_order_dic["original_order_seller_rate_arr"] = original_order_seller_rate
        original_order_dic["original_order_seller_type_arr"] = original_order_seller_type
        original_order_dic["original_order_sku_id_arr"] = original_order_sku_id
        original_order_dic["original_order_sku_properties_name_arr"] = original_order_sku_properties_name
        original_order_dic["original_order_snapshot_url_arr"] = original_order_snapshot_url
        original_order_dic["original_order_status_arr"] = original_order_status
        original_order_dic["original_order_store_code_arr"] = original_order_store_code
        original_order_dic["original_order_title_arr"] = original_order_title
        original_order_dic["original_order_total_fee_arr"] = original_order_total_fee
        original_order_dic["logistics_company_arr"] = original_order_logistics_company
        return original_order_dic
    else:
        return {}


def parse(dic, logger):
    try:
        time_str = datetime.fromtimestamp(dic.get("updated_at", 0)).strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        return []
    plat_goods_id_tmp = dic.get('item_ids', [])
    if not isinstance(plat_goods_id_tmp, list):
        return []
    if int(time_str[0:10].replace("-", "")) not in [int(datetime.now().strftime("%Y%m%d")),
                                                    int((datetime.now() + timedelta(days=-1)).strftime("%Y%m%d"))]:
        return []
    tbext = json.loads(json.dumps(dic.get("tbext", {})))
    # print(type(tbext))
    original_order_dic = json.loads(str(tbext.get("original_order", {})))
    original_orders_dic = original_order_dic.get("orders", {})
    trans_arr = original_orders_dic.get("order", [])
    original_orders_order_dic = {}
    if trans_arr != []:
        original_orders_order_dic = original_order_trans(trans_arr)
    # original_orders_order_dic = original_order_trans(original_orders_dic.get("order"))

    res_dic = dict(
        platform=str(dic.get("platform", "")),  # 平台信息
        order_id=str(dic.get("order_id", "")),  #
        shop_id=str(dic.get("shop_id", "")),  # 1
        status=str(dic.get("status", "")),  # 1
        created_at=dic.get("created_at", 0),  # 1
        updated_at=dic.get("updated_at", 0),  # 1
        #新增脱敏字段real_buyer_nick 2022-08-04
        # by:yangboxiao@temptech.com
        real_buyer_nick=dic.get("real_buyer_nick", ""),
        adjust_fee=str(original_order_dic.get("adjust_fee", "")),
        coupon_fee=original_order_dic.get("coupon_fee", 0),
        buyer_cod_fee=str(original_order_dic.get("buyer_cod_fee", "")),
        buyer_nick=str(dic.get("buyer_id", "")),
        buyer_open_uid=str(original_order_dic.get("buyer_open_uid", "")),
        buyer_rate=str(original_order_dic.get("buyer_rate", "")),
        created=str(original_order_dic.get("created", "")),
        discount_fee=original_order_dic.get("discount_fee", ""),
        is_gift=str(original_order_dic.get("is_gift", "")),
        is_sh_ship=str(original_order_dic.get("is_sh_ship", "")),
        modified=original_order_dic.get("modified", ""),
        new_presell=str(original_order_dic.get("new_presell", "")),
        nr_shop_guide_id=original_order_dic.get("nr_shop_guide_id", ""),
        nr_shop_guide_name=original_order_dic.get("nr_shop_guide_name", ""),
        original_order_adjust_fee_arr=original_orders_order_dic.get("original_order_adjust_fee_arr", []),
        original_order_buyer_rate_arr=original_orders_order_dic.get("original_order_buyer_rate_arr", []),
        original_order_cid_id_arr=original_orders_order_dic.get("original_order_cid_id_arr", []),
        original_order_discount_fee_arr=original_orders_order_dic.get("original_order_discount_fee_arr", []),
        original_order_is_daixiao_arr=original_orders_order_dic.get("original_order_is_daixiao_arr", []),
        original_order_is_oversold_arr=original_orders_order_dic.get("original_order_is_oversold_arr", []),
        original_order_nr_outer_iid_arr=original_orders_order_dic.get("original_order_nr_outer_iid_arr", []),
        original_order_num_arr=original_orders_order_dic.get("original_order_num_arr", []),
        original_order_num_iid_arr=original_orders_order_dic.get("original_order_num_iid_arr", []),
        original_order_oid_arr=original_orders_order_dic.get("original_order_oid_arr", []),
        original_order_oid_str_arr=original_orders_order_dic.get("original_order_oid_str_arr", []),
        original_order_order_from_arr=original_orders_order_dic.get("original_order_order_from_arr", []),
        original_order_outer_iid_arr=original_orders_order_dic.get("original_order_outer_iid_arr", []),
        original_order_outer_sku_id_arr=original_orders_order_dic.get("original_order_outer_sku_id_arr", []),
        original_order_payment_arr=original_orders_order_dic.get("original_order_payment_arr", []),
        original_order_pic_path_arr=original_orders_order_dic.get("original_order_pic_path_arr", []),
        original_order_price_arr=original_orders_order_dic.get("original_order_price_arr", []),
        original_order_refund_status_arr=original_orders_order_dic.get("original_order_refund_status_arr", []),
        original_order_seller_rate_arr=original_orders_order_dic.get("original_order_seller_rate_arr", []),
        original_order_seller_type_arr=original_orders_order_dic.get("original_order_seller_type_arr", []),
        original_order_sku_id_arr=original_orders_order_dic.get("original_order_sku_id_arr", []),
        original_order_sku_properties_name_arr=original_orders_order_dic.get("original_order_sku_properties_name_arr",
                                                                             []),
        original_order_snapshot_url_arr=original_orders_order_dic.get("original_order_snapshot_url_arr", []),
        original_order_status_arr=original_orders_order_dic.get("original_order_status_arr", []),
        original_order_store_code_arr=original_orders_order_dic.get("original_order_store_code_arr", []),
        original_order_title_arr=original_orders_order_dic.get("original_order_title_arr", []),
        original_order_total_fee_arr=original_orders_order_dic.get("original_order_total_fee_arr", []),
        # 新增快递信息
        original_order_logistics_company_arr=original_orders_order_dic.get("logistics_company_arr", []),
        payment=str(original_order_dic.get("payment", "")),
        platform_subsidy_fee=str(original_order_dic.get("platform_subsidy_fee", "")),
        promotion_details=json.dumps(original_order_dic.get("promotion_details", "")),
        received_payment=str(original_order_dic.get("received_payment", "")),
        receiver_address=str(original_order_dic.get("receiver_address", "")),
        receiver_city=str(original_order_dic.get("receiver_city", "")),
        receiver_country=str(original_order_dic.get("receiver_country", "")),
        receiver_district=str(original_order_dic.get("receiver_district", "")),
        receiver_mobile=str(original_order_dic.get("receiver_mobile", "")),
        receiver_name=str(original_order_dic.get("receiver_name", "")),
        receiver_state=str(original_order_dic.get("receiver_state", "")),
        receiver_town=str(original_order_dic.get("receiver_town", "")),
        receiver_zip=str(original_order_dic.get("receiver_zip", "")),
        seller_alipay_no=str(original_order_dic.get("seller_alipay_no", "")),
        seller_email=str(original_order_dic.get("seller_email", "")),
        seller_flag=str(original_order_dic.get("seller_flag", "")),
        seller_mobile=str(original_order_dic.get("seller_mobile", "")),
        seller_nick=str(original_order_dic.get("seller_nick", "")),
        seller_rate=str(original_order_dic.get("seller_rate", "")),
        service_tags=json.dumps(original_order_dic.get("service_tags", "")),
        service_type=str(original_order_dic.get("service_type", "")),
        shipping_type=str(original_order_dic.get("shipping_type", "")),
        original_order_dic_status=str(original_order_dic.get("status", "")),
        tid=str(original_order_dic.get("tid", "")),
        tid_str=str(original_order_dic.get("tid_str", "")),
        title=str(original_order_dic.get("title", "")),
        total_fee=str(original_order_dic.get("total_fee", "")),
        trade_from=str(original_order_dic.get("trade_from", "")),
        type=str(original_order_dic.get("type", "")),
        you_xiang=str(original_order_dic.get("you_xiang", "")),
        day=int(time_str[0:10].replace("-", ""))

    )
    return [res_dic]
