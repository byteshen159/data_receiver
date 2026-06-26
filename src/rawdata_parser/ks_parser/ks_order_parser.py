from datetime import datetime
import traceback

def parse(dic,logger):
    tbext = dic.get('tbext', '')
    try:
        items = tbext.get('items','')[0]
    except Exception as e:
        logger.info(traceback.format_exc())
        return []
    receiver = tbext.get('receiver','')
    if receiver == '':
        receiver = {"name": "","phone": ""}
    try:
        createdat = dic.get('created_at', 0)
        day = datetime.fromtimestamp(createdat).strftime("%Y%m%d")
    except Exception as e:
        return []
    res_dic = dict(
        id=str(dic.get('id', '')),
        platform=str(dic.get('platform', '')),
        order_id=str(dic.get('order_id', '')),
        shop_id=str(dic.get('shop_id', '')),
        seller_id=str(dic.get('seller_id', '')),
        buyer_id=str(dic.get('buyer_id', '')),
        oribuyer_id=str(dic.get('oribuyer_id', '')),
        payment=dic.get('payment', 0),
        address=str(dic.get('address', '')),
        status=str(dic.get('status', '')),
        originstatus=str(dic.get('originstatus', '')),
        steptradestatus=str(dic.get('steptradestatus', '')),
        pushstatus=str(dic.get('pushstatus', '')),
        statushistory=str(dic.get('statushistory', '')),
        created_at=createdat,
        updated_at=dic.get('updated_at', 0),
        buyernick=str(tbext.get('buyernick','')),
        buyerremark = str(tbext.get('buyerremark','')),
        item_id=str(items.get('item_id','')),
        item_name = str(items.get('item_name','')),
        sku_id = str(items.get('sku_id','')),
        sku_name = str(items.get('sku_name','')),
        count = items.get('count',0),
        name=receiver.get('name',''),
        phone = receiver.get('phone',''),
        zip = receiver.get('zip',''),
        sellerflag=tbext.get('sellerflag', 0),
        originalorder=str(tbext.get('originalorder', '')),
        jdext=str(dic.get('jdext', '')),
        pddext=str(dic.get('pddext', '')),
        lazy=str(dic.get('lazy', '')),
        notinwhitelist=str(dic.get('notinwhitelist', '')),
        updatetime=str(dic.get('updatetime', '')),
        updatedesc=str(dic.get('updatedesc', '')),
        day=int(day),
    )
    return [res_dic]