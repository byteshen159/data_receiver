import json
import traceback


def parse(list_dic, logger, **kwargs):
    # logger.info(list_dic)
    if isinstance(list_dic, list):
        tmp_list = []
        for dic in list_dic:
            try:
                time_str = dic.get("time", "1970-01-01 00:00:00")
                property1 = json.dumps(json.loads(dic.get("property", '{}')))
            except Exception as e:
                logger.error(traceback.format_exc())
                # print(traceback.format_exc())
                continue
            res_dic = dict(
                app_id=dic.get("app_id", ""),
                subject_id=dic.get("subject_id", ""),
                custom_dim_0=dic.get("custom_dim_0", ""),
                custom_dim_1=dic.get("custom_dim_1", ""),
                custom_dim_2=dic.get("custom_dim_2", ""),
                custom_dim_3=dic.get("custom_dim_3", ""),
                custom_dim_4=dic.get("custom_dim_4", ""),
                custom_dim_5=dic.get("custom_dim_5", ""),
                custom_dim_6=dic.get("custom_dim_6", ""),
                custom_dim_7=dic.get("custom_dim_7", ""),
                custom_dim_8=dic.get("custom_dim_8", ""),
                custom_dim_9=dic.get("custom_dim_9", ""),
                key=dic.get("key", ""),
                value=int(dic.get("value", 0)),
                time=time_str,
                property=property1,
                day=int(time_str[0:10].replace("-", "")),
            )
            tmp_list.append(res_dic)
        return tmp_list
    else:
        tmp_list = []
        dic = list_dic
        try:
            time_str = dic.get("time", "1970-01-01 00:00:00")
            property1 = json.dumps(json.loads(dic.get("property", '{}')))
        except Exception as e:
            logger.error(traceback.format_exc())
            # print(traceback.format_exc())
            return []
        res_dic = dict(
            app_id=dic.get("app_id", ""),
            subject_id=dic.get("subject_id", ""),
            custom_dim_0=dic.get("custom_dim_0", ""),
            custom_dim_1=dic.get("custom_dim_1", ""),
            custom_dim_2=dic.get("custom_dim_2", ""),
            custom_dim_3=dic.get("custom_dim_3", ""),
            custom_dim_4=dic.get("custom_dim_4", ""),
            custom_dim_5=dic.get("custom_dim_5", ""),
            custom_dim_6=dic.get("custom_dim_6", ""),
            custom_dim_7=dic.get("custom_dim_7", ""),
            custom_dim_8=dic.get("custom_dim_8", ""),
            custom_dim_9=dic.get("custom_dim_9", ""),
            key=dic.get("key", ""),
            value=int(dic.get("value", 0)),
            time=time_str,
            property=property1,
            day=int(time_str[0:10].replace("-", "")),
        )
        tmp_list.append(res_dic)
        return tmp_list


if __name__ == '__main__':
    str1 = """[{"app_id":"corpfans","subject_id":"deliver","key":"5f2a96e75b3ba156a3e01779","custom_dim_0":"17725483062","custom_dim_1":"qianyinjun","custom_dim_2":"ww4128618519222cad","time":"1596689219","day":20200806}]"""
    d1 = json.loads(str1)
    parse(d1, None)
