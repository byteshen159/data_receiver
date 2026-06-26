
def parse(dic, logger):

    create_time = str(dic.get('timestamp', ''))

    res_dic = dict(
        shop_id=str(dic.get('shop_id', '')),
        platform=str(dic.get('platform', '')),
        question_b=int(dic.get('question_b', '')),
        shop_question_sentence=int(dic.get('shop_question_sentence', '')),
        shop_question_word=int(dic.get('shop_question_word', '')),
        shop_precise_intent=int(dic.get('shop_precise_intent', '')),
        size_chart=int(dic.get('size_chart', '')),
        goods_guide=int(dic.get('goods_guide', '')),
        install_fee=int(dic.get('install_fee', '')),
        goods_comparison=int(dic.get('goods_comparison', '')),
        property_question=int(dic.get('property_question', '')),
        create_time=create_time,
        day=int(create_time[0:10].replace("-", "")),
    )
    return [res_dic]
