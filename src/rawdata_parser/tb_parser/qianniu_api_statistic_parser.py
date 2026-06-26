import base64
from Crypto.Cipher import AES
import urllib.parse as urllib_parse
from datetime import datetime

ecb_key = "EmU1P430W7q0s2QR"


class AesEcbCrypt(object):
    def __init__(self):
        self.key = ecb_key.encode('utf-8')
        self.mode = AES.MODE_ECB

    def decrypt(self, text):
        encry_text = base64.decodebytes(text.encode())
        cryptor = AES.new(self.key, self.mode)
        plain_text = str(cryptor.decrypt(encry_text), 'utf-8')
        zeroCount = 0
        for i, v in enumerate(plain_text):
            if ord(v) == 0:
                zeroCount += 1
        return plain_text[0:len(plain_text) - zeroCount]


def url2Dict(url):
    query = urllib_parse.urlparse(url).query
    return dict([(k, v[0]) for k, v in urllib_parse.parse_qs(query).items()])


def parse(dic, logger, *args, **kwargs):
    path = dic.get("path", "")
    url = path.split('?', 1)[0]
    if not url or url != '/client/qianniu_support':
        return []
    # 解析出path数据
    tmp_data = path.split('=', 1)
    if not tmp_data and len(tmp_data) <= 1:
        return []
    cipher = tmp_data[1]
    try:
        aes = AesEcbCrypt()
        plain_text = aes.decrypt(urllib_parse.unquote_plus(cipher))
    except Exception as e:
        logger.info('decrypt error')
        logger.error(e)
        return []
    concat_url = 'http://xxxx?' + plain_text
    para_dict = url2Dict(concat_url)
    sub_nick = para_dict.get("sub_nick", "")
    version = para_dict.get("version", "")
    xd_version = para_dict.get("xd_version", "")
    create_time = datetime.now()
    day = int(create_time.strftime('%Y%m%d'))
    res = dict(
        path=url,
        version=version,
        xd_version=xd_version,
        sub_nick=sub_nick,
        create_time=create_time,
        day=day
    )
    return [res]
