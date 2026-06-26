from datetime import datetime
import traceback
import json, time


def order_status_exchange(erp_order_status):
    order_status_dic = {"1": "XinDingDan",  # 新订单1
                        "2": "DengDaiFuKuan",  # 等待付款2
                        "3": "DengDaiFuKuanQueRen",  # 等待付款确认3
                        "4": "YanChiFuKuanQueRen",  # 延迟付款确认4
                        "5": "ZanTing",  # 暂停5
                        "6": "DianZhangZuiZhongShenHe",  # 店长最终审核6
                        "7": "DengDaiDaYin",  # 等待打印7
                        "8": "DengDaiChuKu",  # 等待出库8
                        "9": "DengDaiDaBao",  # 等待打包9
                        "10": "DengDaiFaHuo",  # 等待发货10
                        "11": "ZiTiTuZhong",  # 自提途中11
                        "12": "ShangMenTiHuo",  # 上门提货12
                        "13": "ZiTiTuiHuo",  # 自提退货13
                        "14": "QueRenZiTi",  # 确认自提14
                        "15": "DengDaiHuiZhi",  # 等待回执15
                        "16": "DengDaiQueRenShouHuo",  # 等待确认收货16
                        "17": "PeiSongTuiHuo",  # 配送退货17
                        "18": "HuoDaoFuKuanQueRen",  # 货到付款确认18
                        "19": "WanCheng",  # 完成19
                        "20": "DengDaiFenQiFuKuan",  # 等待分期付款20
                        "21": "ShouKuanQueRen",  # 收款确认21
                        "22": "SuoDing",  # 锁定22
                        "23": "DengDaiTuiKuan",  # 等待退款23
                        "24": "DengDaiKeHuHuiFu",  # 等待客户回复24
                        "25": "ChangShangQueRenWanCheng",  # 厂商确认完成25
                        "29": "DengDaiSanFangChuKu",  # 等待三方出库29
                        "30": "DengDaiSanFangShouHuo",  # 等待三方发货30
                        "31": "DengDaiSanFangFaHuoWanCheng",  # 等待三方发货完成31
                        "26": "DengDaiZaiShenHe",  # 等待再审核26
                        "27": "DuiZhangZhong",  # 对账中27
                        "28": "TuiKuanZhong",  # 退款中28
                        "-1": "WeiZhi"  # 未知 - 1
                        }

    return order_status_dic.get(erp_order_status, "WeiPiPei")


def parse(dic, logger):
    # 默认是创建订单
    order_time = dic.get("orderCreateTime", "")
    order_create_time = dic.get("orderCreateTime", "")
    order_payment_time = dic.get("orderPaymentTime", "")
    # 当 创建订单时间 为空时 取 order_payment_time,当 支付时间 不为空时 取 order_payment_time
    if order_time == "" or order_payment_time != "":
        order_time = order_payment_time

    # 当变更状态 不为空时：去变更时间
    modified = dic.get("modified", '')

    try:
        if modified != '':
            order_time = str(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(int(modified) / 1000)))
        time_dt = datetime.strptime(order_time, "%Y-%m-%d %H:%M:%S")
        day = int(time_dt.strftime("%Y%m%d"))
    except Exception as e:
        logger.info(e)
        return []

    erp_order_status = str(dic.get("erpOrderStatus", ""))
    yn = str(dic.get("yn", ""))

    # 订单状态为空：不做剔除处理
    order_status = str(dic.get('orderStatus', ''))
    if order_status == '':
        if erp_order_status != '':
            order_status = order_status_exchange(erp_order_status)

    try:
        if modified == '':
            modified = str(int(time.mktime(time.strptime(order_time, "%Y-%m-%d %H:%M:%S"))) * 1000)
    except Exception as e:
        modified = ''

    res_dic = dict(
        order_type=str(dic.get('orderType', '')),
        order_id=str(dic.get('orderId', '')),
        order_create_time=str(order_create_time),
        order_update_time=str(order_time),
        vender_id=str(dic.get('venderId', '')),
        order_status=str(order_status),
        order_payment_type=str(dic.get('orderPaymentType', '')),
        day=day,
        modified_ts=str(modified),
        yn=str(yn),
        erp_order_status=str(erp_order_status),
        order_info=str(json.dumps(dic, ensure_ascii=False))

    )
    return [res_dic]