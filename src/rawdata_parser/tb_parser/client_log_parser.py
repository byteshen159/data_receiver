from datetime import datetime
import json
import copy


def parse_default(dic):
    try:
        time_str = dic.get("create_time", "1970-01-01 00:00:00")
    except Exception as e:
        time_str = "1970-01-01 00:00:00"
    res_dic = dict(
        app_id=dic.get("app_id", ""),
        platform=dic.get("platform", ""),
        channel=dic.get("channel", ""),
        distinct_id=dic.get("distinct_id", ""),
        account_name=dic.get("account_name", ""),
        plat_client_version=dic.get("plat_client_version", ""),
        temp_client_version=dic.get("temp_client_version", ""),
        track_id=dic.get("track_id", ""),
        type=dic.get("type", ""),
        event=dic.get("event", ""),
        element=str(dic.get("element", "")),
        properties=str(dic.get("properties", "")),
        client_time=str(dic.get("client_time", "")),
        create_time=time_str,
        shop_name='',
        user_name='',
        is_first=1,
        shop_id='',
        device_id=str(dic.get("device_id", "")),
        day=int(time_str[0:10].replace("-", "")),

    )
    return [res_dic]


def handle_element_3000004(dict_input):
    try:
        time_str = dict_input.get("create_time", "1970-01-01 00:00:00")
    except Exception as e:
        time_str = "1970-01-01 00:00:00"
    res_dic = dict(
        app_id=dict_input.get("app_id", ""),
        platform=dict_input.get("platform", ""),
        channel=dict_input.get("channel", ""),
        distinct_id=dict_input.get("distinct_id", ""),
        account_name=dict_input.get("account_name", ""),
        plat_client_version=dict_input.get("plat_client_version", ""),
        temp_client_version=dict_input.get("temp_client_version", ""),
        track_id=dict_input.get("track_id", ""),
        type=dict_input.get("type", ""),
        event=dict_input.get("event", ""),
        element=str(dict_input.get("element", "")),
        properties="",
        client_time=str(dict_input.get("client_time", "")),
        create_time=time_str,
        shop_name='',
        user_name='',
        is_first=1,
        shop_id='',
        device_id=str(dict_input.get("device_id", "")),
        day=int(time_str[0:10].replace("-", "")),
    )
    json_properties = json.loads(dict_input.get("properties", ""))
    res_list = flatten_dict_properties_3000004(json_properties, res_dic)
    return res_list


def flatten_dict_properties_3000004(pro_dict, outer_dict):
    res_list = []
    if pro_dict == "":
        outer_dict['properties'] = ''
        res_list.append(outer_dict)
        return res_list

    dict_tmp = dict()
    for (k, v) in pro_dict.items():
        if k != "api_req_statistics" or k != 'nicks':
            dict_tmp[k] = v
    nicks = pro_dict.get('nicks', [])
    if nicks:
        flag = True
        for nick in nicks:
            # multiple user_name and multiple api_statistics
            api_list = pro_dict.get("api_req_statistics", [])
            if api_list and isinstance(api_list, list):
                for one_str in api_list:
                    outer_dict_tmp = outer_dict.copy()
                    # important part flatten data
                    if flag:
                        outer_dict_tmp['is_first'] = 1
                    else:
                        outer_dict_tmp['is_first'] = 0
                    if len(nick.split(':', 1)) > 1:
                        outer_dict_tmp['user_name'] = nick.split(':', 1)[1].strip()
                        outer_dict_tmp['shop_name'] = nick.split(':', 1)[0].strip()
                    else:
                        outer_dict_tmp['user_name'] = nick.split(':', 1)[0].strip() + '.主账号'
                        outer_dict_tmp['shop_name'] = nick.split(':', 1)[0].strip()
                    dict_new = copy.deepcopy(dict_tmp)
                    dict_new["api_req_statistics"] = one_str
                    outer_dict_tmp["properties"] = json.dumps(dict_new, ensure_ascii=False)
                    res_list.append(outer_dict_tmp)
            if flag:
                flag = False
            else:
                # not contain the api message, then copy it without this part

                outer_dict_tmp = copy.deepcopy(outer_dict)
                if flag:
                    outer_dict_tmp['is_first'] = 1
                    flag = False
                else:
                    outer_dict_tmp['is_first'] = 0
                if len(nick.split(':', 1)) > 1:
                    outer_dict_tmp['user_name'] = nick.split(':', 1)[1].strip()
                    outer_dict_tmp['shop_name'] = nick.split(':', 1)[0].strip()
                else:
                    outer_dict_tmp['user_name'] = nick.split(':', 1)[0].strip() + '.主账号'
                    outer_dict_tmp['shop_name'] = nick.split(':', 1)[0].strip()
                dict_new = copy.deepcopy(dict_tmp)
                outer_dict_tmp["properties"] = json.dumps(dict_new, ensure_ascii=False)
                res_list.append(outer_dict_tmp)
    else:
        # for old version data process
        # one user_name
        api_list = pro_dict.get("api_req_statistics", [])
        if api_list and isinstance(api_list, list):
            flag = True
            for one_str in api_list:
                # for multiple api
                outer_dict_tmp = outer_dict.copy()
                # important part flatten data
                if flag:
                    flag = False
                    outer_dict_tmp['is_first'] = 1
                else:
                    outer_dict_tmp['is_first'] = 0
                dict_new = copy.deepcopy(dict_tmp)
                dict_new["api_req_statistics"] = one_str
                outer_dict_tmp["properties"] = json.dumps(dict_new, ensure_ascii=False)
                res_list.append(outer_dict_tmp)
        else:
            # not contain the api message, then copy it without this part
            outer_dict_tmp = outer_dict.copy()
            dict_new = dict_tmp.copy()
            outer_dict_tmp["properties"] = json.dumps(dict_new, ensure_ascii=False)
            res_list.append(outer_dict_tmp)
    return res_list


# for element 3000005
def handle_element_3000005(dict_input):
    try:
        time_str = dict_input.get("create_time", "1970-01-01 00:00:00")
    except Exception as e:
        time_str = "1970-01-01 00:00:00"
    res_dic = dict(
        app_id=dict_input.get("app_id", ""),
        platform=dict_input.get("platform", ""),
        channel=dict_input.get("channel", ""),
        distinct_id=dict_input.get("distinct_id", ""),
        account_name=dict_input.get("account_name", ""),
        plat_client_version=dict_input.get("plat_client_version", ""),
        temp_client_version=dict_input.get("temp_client_version", ""),
        track_id=dict_input.get("track_id", ""),
        type=dict_input.get("type", ""),
        event=dict_input.get("event", ""),
        element=str(dict_input.get("element", "")),
        properties="",
        client_time=str(dict_input.get("client_time", "")),
        create_time=time_str,
        shop_name='',
        user_name='',
        is_first=1,
        shop_id='',
        device_id=str(dict_input.get("device_id", "")),
        day=int(time_str[0:10].replace("-", "")),
    )
    json_properties = json.loads(dict_input.get("properties", ""))
    res_list = flatten_dict_properties_3000005(json_properties, res_dic)
    return res_list


def flatten_dict_properties_3000005(pro_dict, outer_dict):
    res_list = []
    if pro_dict == "":
        outer_dict['properties'] = ''
        res_list.append(outer_dict)
        return res_list

    dict_tmp = pro_dict.copy()
    nicks = pro_dict.get('nicks', [])
    if nicks:
        flag = True
        for nick in nicks:
            # multiple user_name and multiple api_statistics
            outer_dict_tmp = copy.deepcopy(outer_dict)
            # important part flatten data
            if flag:
                outer_dict_tmp['is_first'] = 1
                flag = False
            else:
                outer_dict_tmp['is_first'] = 0
            if len(nick.split(':', 1)) > 1:
                outer_dict_tmp['user_name'] = nick.split(':', 1)[1].strip()
                outer_dict_tmp['shop_name'] = nick.split(':', 1)[0].strip()
            else:
                outer_dict_tmp['user_name'] = nick.split(':', 1)[0].strip() + '.主账号'
                outer_dict_tmp['shop_name'] = nick.split(':', 1)[0].strip()
            dict_new = copy.deepcopy(dict_tmp)
            outer_dict_tmp["properties"] = json.dumps(dict_new, ensure_ascii=False)
            res_list.append(outer_dict_tmp)
    elif 'snick' in pro_dict.keys():
        outer_dict_tmp = copy.deepcopy(outer_dict)
        snick = pro_dict.get('snick', '')
        if len(snick.split(':', 1)) > 1:
            outer_dict_tmp['user_name'] = snick.split(':', 1)[1].strip()
            outer_dict_tmp['shop_name'] = snick.split(':', 1)[0].strip()
        else:
            outer_dict_tmp['user_name'] = snick.split(':', 1)[0].strip() + '.主账号'
            outer_dict_tmp['shop_name'] = snick.split(':', 1)[0].strip()
        dict_new = copy.deepcopy(dict_tmp)
        outer_dict_tmp["properties"] = json.dumps(dict_new, ensure_ascii=False)
        res_list.append(outer_dict_tmp)

    else:
        # for old version data process
        # one user_name
        # not contain the api message, then copy it without this part
        outer_dict_tmp = copy.deepcopy(outer_dict)
        dict_new = copy.deepcopy(dict_tmp)
        outer_dict_tmp["properties"] = json.dumps(dict_new, ensure_ascii=False)
        res_list.append(outer_dict_tmp)
    return res_list


# for element 3000006
def handle_element_3000006(dict_input):
    try:
        time_str = dict_input.get("create_time", "1970-01-01 00:00:00")
    except Exception as e:
        time_str = "1970-01-01 00:00:00"
    res_dic = dict(
        app_id=dict_input.get("app_id", ""),
        platform=dict_input.get("platform", ""),
        channel=dict_input.get("channel", ""),
        distinct_id=dict_input.get("distinct_id", ""),
        account_name=dict_input.get("account_name", ""),
        plat_client_version=dict_input.get("plat_client_version", ""),
        temp_client_version=dict_input.get("temp_client_version", ""),
        track_id=dict_input.get("track_id", ""),
        type=dict_input.get("type", ""),
        event=dict_input.get("event", ""),
        element=str(dict_input.get("element", "")),
        properties='',
        client_time=str(dict_input.get("client_time", "")),
        create_time=time_str,
        shop_name='',
        user_name='',
        is_first=1,
        shop_id='',
        device_id=str(dict_input.get("device_id", "")),
        day=int(time_str[0:10].replace("-", "")),
    )
    json_properties = json.loads(dict_input.get("properties", ""))
    res_list = flatten_dict_properties_3000006(json_properties, res_dic)
    return res_list


def flatten_dict_properties_3000006(pro_dict, outer_dict):
    res_list = []
    if pro_dict == "" or not isinstance(pro_dict,dict):
        outer_dict['properties'] = ''
        res_list.append(outer_dict)
        return res_list
    dict_tmp = dict()
    for (k, v) in pro_dict.items():
        if k != "net_detect_result":
            dict_tmp[k] = v
    # dict_tmp = pro_dict.copy()
    nicks = pro_dict.get('nicks', [])
    if nicks:
        flag = True
        for nick in nicks:
            # multiple user_name and multiple api_statistics
            outer_dict_tmp = copy.deepcopy(outer_dict)
            # important part flatten data
            if flag:
                outer_dict_tmp['is_first'] = 1
                flag = False
            else:
                outer_dict_tmp['is_first'] = 0
            if len(nick.split(':', 1)) > 1:
                outer_dict_tmp['user_name'] = nick.split(':', 1)[1].strip()
                outer_dict_tmp['shop_name'] = nick.split(':', 1)[0].strip()
            else:
                outer_dict_tmp['user_name'] = nick.split(':', 1)[0].strip() + '.主账号'
                outer_dict_tmp['shop_name'] = nick.split(':', 1)[0].strip()
            # do net_detect_result
            net_detect_result = pro_dict.get('net_detect_result', [])
            if net_detect_result:
                for net_detect in net_detect_result:
                    outer_dict_tmp_2 = copy.deepcopy(outer_dict_tmp)
                    dict_tmp_new = copy.deepcopy(dict_tmp)
                    dict_tmp_new["net_detect_result"] = net_detect
                    outer_dict_tmp_2["properties"] = json.dumps(dict_tmp_new, ensure_ascii=False)
                    res_list.append(outer_dict_tmp_2)
            else:
                dict_tmp_new = copy.deepcopy(dict_tmp)
                dict_tmp_new["net_detect_result"] = ''
                outer_dict_tmp["properties"] = json.dumps(dict_tmp_new, ensure_ascii=False)
                res_list.append(outer_dict_tmp)

    else:
        # for old version data process
        # one user_name
        # not contain the api message, then copy it without this part
        distinct_id = outer_dict.get('distinct_id', '')
        outer_dict_tmp = copy.deepcopy(outer_dict)
        if distinct_id:
            if len(distinct_id.split(':', 1)) > 1:
                outer_dict_tmp['user_name'] = distinct_id.split(':', 1)[1].strip()
                outer_dict_tmp['shop_name'] = distinct_id.split(':', 1)[0].strip()
            else:
                outer_dict_tmp['user_name'] = distinct_id.split(':', 1)[0].strip() + '.主账号'
                outer_dict_tmp['shop_name'] = distinct_id.split(':', 1)[0].strip()
        outer_dict_tmp["properties"] = json.dumps(pro_dict, ensure_ascii=False)
        res_list.append(outer_dict_tmp)
    return res_list


# for element 300000
# for crash
def handle_element_3000007(dict_input):
    try:
        time_str = dict_input.get("create_time", "1970-01-01 00:00:00")
    except Exception as e:
        time_str = "1970-01-01 00:00:00"
    res_dic = dict(
        app_id=dict_input.get("app_id", ""),
        platform=dict_input.get("platform", ""),
        channel=dict_input.get("channel", ""),
        distinct_id=dict_input.get("distinct_id", ""),
        account_name=dict_input.get("account_name", ""),
        plat_client_version=dict_input.get("plat_client_version", ""),
        temp_client_version=dict_input.get("temp_client_version", ""),
        track_id=dict_input.get("track_id", ""),
        type=dict_input.get("type", ""),
        event=dict_input.get("event", ""),
        element=str(dict_input.get("element", "")),
        properties=dict_input.get("properties", ""),
        client_time=str(dict_input.get("client_time", "")),
        create_time=time_str,
        shop_name='',
        user_name='',
        is_first=1,
        shop_id='',
        device_id=str(dict_input.get("device_id", "")),
        day=int(time_str[0:10].replace("-", "")),
    )
    json_properties = json.loads(dict_input.get("properties", ""))
    res_list = flatten_dict_properties_3000007(json_properties, res_dic)
    return res_list


def flatten_dict_properties_3000007(pro_dict, outer_dict):
    res_list = []
    if pro_dict == "":
        outer_dict['properties'] = ''
        res_list.append(outer_dict)
        return res_list
    nicks = pro_dict.get('nicks', [])
    is_str=False
    if nicks and isinstance(nicks, str):
        if len(nicks) > 2:
            is_str=True
            nicks = nicks[1:-1].split(',')
    if nicks:
        flag = True
        for nick in nicks:
            if len(nick) > 2:
                if is_str:
                    nick = nick[1:-1]
            else:
                return []
            # multiple user_name and multiple api_statistics
            outer_dict_tmp = copy.deepcopy(outer_dict)
            # important part flatten data
            if flag:
                outer_dict_tmp['is_first'] = 1
                flag = False
            else:
                outer_dict_tmp['is_first'] = 0
            if len(nick.split(':', 1)) > 1:
                outer_dict_tmp['user_name'] = nick.split(':', 1)[1].strip()
                outer_dict_tmp['shop_name'] = nick.split(':', 1)[0].strip()
            else:
                outer_dict_tmp['user_name'] = nick.split(':', 1)[0].strip() + '.主账号'
                outer_dict_tmp['shop_name'] = nick.split(':', 1)[0].strip()
            res_list.append(outer_dict_tmp)
    else:
        distinct_id = outer_dict.get('distinct_id', '')
        outer_dict_tmp = copy.deepcopy(outer_dict)
        if distinct_id:
            if len(distinct_id.split(':', 1)) > 1:
                outer_dict_tmp['user_name'] = distinct_id.split(':', 1)[1].strip()
                outer_dict_tmp['shop_name'] = distinct_id.split(':', 1)[0].strip()
            else:
                outer_dict_tmp['user_name'] = distinct_id.split(':', 1)[0].strip() + '.主账号'
                outer_dict_tmp['shop_name'] = distinct_id.split(':', 1)[0].strip()
        res_list.append(outer_dict_tmp)
    return res_list


def handle_element_3000001_2(dict_input):
    try:
        time_str = dict_input.get("create_time", "1970-01-01 00:00:00")
    except Exception as e:
        time_str = "1970-01-01 00:00:00"
    res_dic = dict(
        app_id=dict_input.get("app_id", ""),
        platform=dict_input.get("platform", ""),
        channel=dict_input.get("channel", ""),
        distinct_id=dict_input.get("distinct_id", ""),
        account_name=dict_input.get("account_name", ""),
        plat_client_version=dict_input.get("plat_client_version", ""),
        temp_client_version=dict_input.get("temp_client_version", ""),
        track_id=dict_input.get("track_id", ""),
        type=dict_input.get("type", ""),
        event=dict_input.get("event", ""),
        element=str(dict_input.get("element", "")),
        properties=dict_input.get("properties", ""),
        client_time=str(dict_input.get("client_time", "")),
        create_time=time_str,
        shop_name='',
        user_name='',
        is_first=1,
        shop_id='',
        device_id=str(dict_input.get("device_id", "")),
        day=int(time_str[0:10].replace("-", "")),
    )
    json_properties = json.loads(dict_input.get("properties", ""))
    res_list = flatten_dict_properties_3000001_2(json_properties, res_dic)
    return res_list


def flatten_dict_properties_3000001_2(pro_dict, outer_dict):
    res_list = []
    if pro_dict == "":
        outer_dict['properties'] = ''
        res_list.append(outer_dict)
        return res_list
    nicks = pro_dict.get('nicks', [])
    if nicks:
        flag = True
        for nick in nicks:
            # multiple user_name and multiple api_statistics
            outer_dict_tmp = copy.deepcopy(outer_dict)
            # important part flatten data
            if flag:
                outer_dict_tmp['is_first'] = 1
                flag = False
            else:
                outer_dict_tmp['is_first'] = 0
            if len(nick.split(':', 1)) > 1:
                outer_dict_tmp['user_name'] = nick.split(':', 1)[1].strip()
                outer_dict_tmp['shop_name'] = nick.split(':', 1)[0].strip()
            else:
                outer_dict_tmp['user_name'] = nick.split(':', 1)[0].strip() + '.主账号'
                outer_dict_tmp['shop_name'] = nick.split(':', 1)[0].strip()
            res_list.append(outer_dict_tmp)
    else:
        # for old version data process
        # one user_name
        # not contain the api message, then copy it without this part

        distinct_id = outer_dict.get('distinct_id', '')
        outer_dict_tmp = copy.deepcopy(outer_dict)
        if distinct_id:
            if len(distinct_id.split(':', 1)) > 1:
                outer_dict_tmp['user_name'] = distinct_id.split(':', 1)[1].strip()
                outer_dict_tmp['shop_name'] = distinct_id.split(':', 1)[0].strip()
            else:
                outer_dict_tmp['user_name'] = distinct_id.split(':', 1)[0].strip() + '.主账号'
                outer_dict_tmp['shop_name'] = distinct_id.split(':', 1)[0].strip()
        res_list.append(outer_dict_tmp)
    return res_list


def handle_element_3000003(dict_input):
    try:
        time_str = dict_input.get("create_time", "1970-01-01 00:00:00")
    except Exception as e:
        time_str = "1970-01-01 00:00:00"
    res_dic = dict(
        app_id=dict_input.get("app_id", ""),
        platform=dict_input.get("platform", ""),
        channel=dict_input.get("channel", ""),
        distinct_id=dict_input.get("distinct_id", ""),
        account_name=dict_input.get("account_name", ""),
        plat_client_version=dict_input.get("plat_client_version", ""),
        temp_client_version=dict_input.get("temp_client_version", ""),
        track_id=dict_input.get("track_id", ""),
        type=dict_input.get("type", ""),
        event=dict_input.get("event", ""),
        element=str(dict_input.get("element", "")),
        properties=dict_input.get("properties", ""),
        client_time=str(dict_input.get("client_time", "")),
        create_time=time_str,
        shop_name='',
        user_name='',
        is_first=1,
        shop_id='',
        device_id=str(dict_input.get("device_id", "")),
        day=int(time_str[0:10].replace("-", "")),
    )
    json_properties = json.loads(dict_input.get("properties", ""))
    res_list = flatten_dict_properties_3000003(json_properties, res_dic)
    return res_list


def flatten_dict_properties_3000003(pro_dict, outer_dict):
    res_list = []
    if pro_dict == "":
        outer_dict['properties'] = ''
        res_list.append(outer_dict)
        return res_list
    nicks = pro_dict.get('snick', [])
    if nicks:
        flag = True
        for nick in nicks:
            # multiple user_name and multiple api_statistics
            outer_dict_tmp = copy.deepcopy(outer_dict)
            # important part flatten data
            if flag:
                outer_dict_tmp['is_first'] = 1
                flag = False
            else:
                outer_dict_tmp['is_first'] = 0
            if len(nick.split(':', 1)) > 1:
                outer_dict_tmp['user_name'] = nick.split(':', 1)[1].strip()
                outer_dict_tmp['shop_name'] = nick.split(':', 1)[0].strip()
            else:
                outer_dict_tmp['user_name'] = nick.split(':', 1)[0].strip() + '.主账号'
                outer_dict_tmp['shop_name'] = nick.split(':', 1)[0].strip()
            res_list.append(outer_dict_tmp)
    else:
        # for old version data process
        # one user_name
        # not contain the api message, then copy it without this part

        distinct_id = outer_dict.get('distinct_id', '')
        outer_dict_tmp = copy.deepcopy(outer_dict)
        if distinct_id:
            if len(distinct_id.split(':', 1)) > 1:
                outer_dict_tmp['user_name'] = distinct_id.split(':', 1)[1].strip()
                outer_dict_tmp['shop_name'] = distinct_id.split(':', 1)[0].strip()
            else:
                outer_dict_tmp['user_name'] = distinct_id.split(':', 1)[0].strip() + '.主账号'
                outer_dict_tmp['shop_name'] = distinct_id.split(':', 1)[0].strip()
        res_list.append(outer_dict_tmp)
    return res_list


def parse(json_dict_one,looger1):
    # flatten_res 展平结果
    flatten_res = []
    element = json_dict_one.get("element")
    if element == '3000004':
        res_3000004 = handle_element_3000004(json_dict_one)
        flatten_res = res_3000004
    elif element == '3000005':
        res_3000005 = handle_element_3000005(json_dict_one)
        flatten_res = res_3000005
    elif element == '3000006':
        res_3000006 = handle_element_3000006(json_dict_one)
        flatten_res = res_3000006
    elif element == '3000007':
        res_3000007 = handle_element_3000007(json_dict_one)
        flatten_res = res_3000007
    elif element == '3000001' or element == '3000002':
        res_3000001_2 = handle_element_3000001_2(json_dict_one)
        flatten_res = res_3000001_2
    elif element == '3000003':
        res_3000003 = handle_element_3000003(json_dict_one)
        flatten_res = res_3000003
    else:
        flatten_res = parse_default(json_dict_one)
    return flatten_res

# if __name__ == '__main__':
#     json2 = """{\"mac_addr\":\"b4-2e-99-1c-7a-bd\",\"nicks\":\"[\\\"斯凯沃夫钣神专卖店:小花\\\",\\\"海尔太和通达专卖店:壹壹\\\"]\",\"timestamp\":\"2020-05-16 16:10:32\"}"""
#     json_dict1 = json.loads(json2)
#     json_dict2 = dict()
#     json_dict2["properties"] = json.dumps(json_dict1)
#     json_dict2["app_id"] = "x12"
#     json_dict2["element"] = "3000007"
#     json_dict2["distinct_id"] = "尚鼎牛服饰专营店:尚鼎牛专营店喵喵"
#     list1 = parse(json_dict2)
#     for one in list1:
#         print(one)
