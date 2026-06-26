# coding utf-8
# input: 消息体的Properties["xd-metadata"]
# return: dict(), 按标记信息格式解析之后的k-v map


MD_KEY = "xd-metadata"
PT_KEY = "flow_color"
PT_VALUE = "pt"


def load_md_map(md_value_str):
    d = {}
    for k in md_value_str.split("||"):
        if not k:
            continue
        iterms = k.split("=")
        if len(iterms) == 2:
            d[iterms[0]] = iterms[1]
    return d


def is_test(md_map):
    return md_map.get(PT_KEY, "") == PT_VALUE


# input: pulsar msg
def Is_test_msg(msg):
    p_map = msg.properties()
    if not p_map:
        return False
    md_value = p_map.get(MD_KEY, "")
    if not md_value:
        return False
    md_map = load_md_map(md_value)
    return is_test(md_map)
