# coding:utf-8
from datetime import datetime, timedelta
import json


# 原始订单json 展平。
def original_order_trans(arr):
    original_order_dic = {}
    if len(arr) > 0:
        original_order_adjust_fee = []
        original_order_cid_id = []
        original_order_discount_fee = []
        original_order_nr_outer_iid = []
        original_order_logistics_company = []
        original_order_num = []
        original_order_num_iid = []
        original_order_oid = []
        original_order_outer_sku_id = []
        original_order_part_mjz_discount = []
        original_order_divide_order_fee = []
        original_order_payment = []
        original_order_price = []
        original_order_refund_status = []
        original_order_sku_id = []
        original_order_status = []
        original_order_store_code = []
        original_order_title = []
        original_order_total_fee = []
        for item in arr:
            original_order_adjust_fee.append(item.get("adjust_fee", ''))  # 手工调整金额
            original_order_cid_id.append(str(item.get("cid", '')))  # 类目id
            original_order_discount_fee.append(str(item.get("discount_fee", '')))  # 子订单级订单优惠金额。精确到2位小数
            original_order_nr_outer_iid.append(str(item.get("nr_outer_iid", "")))  # 新零售商家端商品唯一编号
            original_order_logistics_company.append(str(item.get("logistics_company", "")))  # 发货公司
            original_order_num.append(str(item.get("num", "0")))  # 购买数量。取值范围:大于零的整数
            original_order_num_iid.append(str(item.get("num_iid", "")))  # 商品数字ID
            original_order_oid.append(str(item.get("oid", "")))  # 子订单编号
            original_order_outer_sku_id.append(str(item.get("outer_sku_id", "")))  # 外部网店自己定义的Sku编号
            original_order_part_mjz_discount.append(str(item.get("part_mjz_discount", "")))  # 优惠分摊
            original_order_divide_order_fee.append(str(item.get("divide_order_fee", "")))  # 分摊之后的实付金额
            original_order_payment.append(str(item.get("payment", "")))  # 子订单实付金额
            original_order_price.append(str(item.get("price", "")))  # 商品价格
            original_order_refund_status.append(str(item.get("refund_status", "")))  # 退款状态
            original_order_sku_id.append(str(item.get("sku_id", "")))  # 商品的最小库存单位Sku的id.
            original_order_status.append(str(item.get("status", "")))  # 交易状态
            original_order_store_code.append(str(item.get("store_code", "")))  # 发货的仓库编码
            original_order_title.append(str(item.get("title", "")))  # 商品名称
            original_order_total_fee.append(str(item.get("total_fee", "")))  # 服务子订单总费用
        original_order_dic["original_order_adjust_fee_arr"] = original_order_adjust_fee
        original_order_dic["original_order_cid_id_arr"] = original_order_cid_id
        original_order_dic["original_order_discount_fee_arr"] = original_order_discount_fee
        original_order_dic["original_order_nr_outer_iid_arr"] = original_order_nr_outer_iid
        original_order_dic["original_order_logistics_company_arr"] = original_order_logistics_company
        original_order_dic["original_order_num_arr"] = original_order_num
        original_order_dic["original_order_num_iid_arr"] = original_order_num_iid
        original_order_dic["original_order_oid_arr"] = original_order_oid
        original_order_dic["original_order_outer_sku_id_arr"] = original_order_outer_sku_id
        original_order_dic["original_order_part_mjz_discount_arr"] = original_order_part_mjz_discount
        original_order_dic["original_order_divide_order_fee_arr"] = original_order_divide_order_fee
        original_order_dic["original_order_payment_arr"] = original_order_payment
        original_order_dic["original_order_price_arr"] = original_order_price
        original_order_dic["original_order_refund_status_arr"] = original_order_refund_status
        original_order_dic["original_order_sku_id_arr"] = original_order_sku_id
        original_order_dic["original_order_status_arr"] = original_order_status
        original_order_dic["original_order_store_code_arr"] = original_order_store_code
        original_order_dic["original_order_title_arr"] = original_order_title
        original_order_dic["original_order_total_fee_arr"] = original_order_total_fee

        return original_order_dic
    else:
        return {}


def arr_2_str(json_arr):
    res = []
    for j in json_arr:
        res.append(json.dumps(j, ensure_ascii=False))
    return res


def parse(dic, logger):
    try:
        time_str = datetime.fromtimestamp(dic.get("updated_at", 0)).strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        return []
    # 推送了历史消息过滤掉
    if int(time_str[0:10].replace("-", "")) not in [int(datetime.now().strftime("%Y%m%d")),
                                                    int((datetime.now() + timedelta(days=-1)).strftime("%Y%m%d"))]:
        return []
    plat_goods_id_tmp = dic.get('item_ids', [])
    if not isinstance(plat_goods_id_tmp, list):
        return []

    status_history = dic.get('status_history', [])
    if not isinstance(plat_goods_id_tmp, list):
        status_history = []

    tbext = json.loads(json.dumps(dic.get("tbext", {})))
    original_order_dic = json.loads(str(tbext.get("original_order", {})))
    original_orders_dic = original_order_dic.get("orders", {})

    trans_arr = original_orders_dic.get("order", [])
    # 过滤掉订单备注修改等状态，只保留订单状态变更类型
    # action_type=order_memo_msg 表示备注变更
    # action_type=order_status_msg 表示订单状态变更( 这个应该是你需要的)
    # action_type=order_memo_msg 表示订单地址变更
    # action_type   = "order_other_msg"  表示其他订单消息
    action_type = dic.get("action_type", "")
    if action_type not in ("", "order_status_msg"):
        return []

    original_orders_order_dic = {}
    if trans_arr != []:
        original_orders_order_dic = original_order_trans(trans_arr)
        # print(original_orders_order_dic)

    try:
        tbext.pop('original_order')
        tbext_str = json.dumps(tbext, ensure_ascii=False)

        original_order_dic.pop("orders")
        original_order_dic_str = json.dumps(original_order_dic, ensure_ascii=False)

        original_orders_dic.pop("order")
        original_orders_dic_str = json.dumps(original_orders_dic, ensure_ascii=False)
    except Exception as e:
        tbext_str = json.dumps(tbext, ensure_ascii=False)
        original_order_dic_str = json.dumps(original_order_dic, ensure_ascii=False)
        original_orders_dic_str = json.dumps(original_orders_dic, ensure_ascii=False)

    res_dic = dict(
        platform=str(dic.get("platform", "")),  # 平台信息
        order_id=str(dic.get("order_id", "")),  #
        shop_id=str(dic.get("shop_id", "")),  # 1
        buyer_nick=dic.get("buyer_id", ""),
        # 新增脱敏字段real_buyer_nick 2022-08-04
        # by:yangboxiao@temptech.com
        real_buyer_nick=dic.get("real_buyer_nick", ""),
        payment=str(dic.get("payment", "0")),
        buyer_remark=str(dic.get("buyer_remark", "")),
        status=str(dic.get("status", "")),  # 1
        created_at=dic.get("created_at", 0),  # 1
        updated_at=dic.get("updated_at", 0),  # 1
        item_ids=plat_goods_id_tmp,
        origin_status=str(dic.get("origin_status", "")),
        step_trade_status=str(dic.get("step_trade_status", "")),
        seller_memo=str(dic.get("seller_memo", "")),
        step_paid_fee=str(dic.get("step_paid_fee", "")),
        status_history=arr_2_str(status_history),
        original_order_id=str(dic.get("original_order_id", "")),
        tbext_info=str(tbext_str),
        original_order_info=original_order_dic_str,
        original_order_orders_info=original_orders_dic_str,
        original_order_orders_order_arr=arr_2_str(trans_arr),
        original_order_adjust_fee_arr=original_orders_order_dic.get("original_order_adjust_fee_arr", []),
        original_order_cid_id_arr=original_orders_order_dic.get("original_order_cid_id_arr", []),
        original_order_discount_fee_arr=original_orders_order_dic.get("original_order_discount_fee_arr", []),
        original_order_nr_outer_iid_arr=original_orders_order_dic.get("original_order_nr_outer_iid_arr", []),
        original_order_logistics_company_arr=original_orders_order_dic.get("original_order_logistics_company_arr", []),
        original_order_num_arr=original_orders_order_dic.get("original_order_num_arr", []),
        original_order_num_iid_arr=original_orders_order_dic.get("original_order_num_iid_arr", []),
        original_order_oid_arr=original_orders_order_dic.get("original_order_oid_arr", []),
        original_order_outer_sku_id_arr=original_orders_order_dic.get("original_order_outer_sku_id_arr", []),
        original_order_part_mjz_discount_arr=original_orders_order_dic.get("original_order_part_mjz_discount_arr", []),
        original_order_divide_order_fee_arr=original_orders_order_dic.get("original_order_divide_order_fee_arr", []),
        original_order_payment_arr=original_orders_order_dic.get("original_order_payment_arr", []),
        original_order_price_arr=original_orders_order_dic.get("original_order_price_arr", []),
        original_order_refund_status_arr=original_orders_order_dic.get("original_order_refund_status_arr", []),
        original_order_sku_id_arr=original_orders_order_dic.get("original_order_sku_id_arr", []),
        original_order_status_arr=original_orders_order_dic.get("original_order_status_arr", []),
        original_order_store_code_arr=original_orders_order_dic.get("original_order_store_code_arr", []),
        original_order_title_arr=original_orders_order_dic.get("original_order_title_arr", []),
        original_order_total_fee_arr=original_orders_order_dic.get("original_order_total_fee_arr", []),
        original_order_adjust_fee=str(original_order_dic.get("adjust_fee", "")),
        original_order_buyer_cod_fee=str(original_order_dic.get("buyer_cod_fee", "")),
        original_order_coupon_fee=str(original_order_dic.get("coupon_fee", "")),
        original_order_discount_fee=str(original_order_dic.get("discount_fee", "")),
        original_order_post_fee=str(original_order_dic.get("post_fee", "")),
        original_order_received_payment=str(original_order_dic.get("received_payment", "")),
        original_order_total_fee=str(original_order_dic.get("total_fee", "")),
        original_order_type=str(original_order_dic.get("type", "")),
        day=int(time_str[0:10].replace("-", ""))

    )
    return [res_dic]
