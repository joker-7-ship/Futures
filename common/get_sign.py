import collections
import urllib.parse
import hashlib
import json
import requests
from common.config import Api1Prd, symbol, secret_key1, Api1Uat

def generate_signature(params):
    sorted_params = collections.OrderedDict(sorted(params.items()))
    encoded_params = urllib.parse.urlencode(sorted_params)
    encoded_params = encoded_params.replace("%40", "@").replace("%2F", "/").replace("%25", "%").replace("%2A", "*")
    encoded_params = str(encoded_params)
    print(encoded_params)
    hash_object = hashlib.md5(encoded_params.encode())
    hash_str = hash_object.hexdigest()
    if "secret_key" in params:
        params.pop("secret_key")
    params["sign"] = hash_str
    return params
    print(params)
#
# # PRD
# def get_token(params):
#     data = generate_signature(params)
#     print(data)
#     response_login = requests.post(url=Api1Prd + "/v1/user/login", data=data)
#     response_login_data = response_login.json()
#     assert "token" in response_login_data, response_login_data
#     token = response_login.json()["token"]
#     group_id = response_login.json()["account"]["account_groupid"]
#     account_id = response_login.json()["account"]["id"]
#     return token, group_id, account_id

# UAT
def get_token(params):
    data = generate_signature(params)
    response_login = requests.post(url=Api1Uat + "/v1/user/login", data=data)
    print(data)
    response_login_data = response_login.json()
    assert "token" in response_login_data, response_login_data
    token = response_login.json()["token"]
    group_id = response_login.json()["account"]["account_groupid"]
    account_id = response_login.json()["account"]["id"]
    return token, group_id, account_id

def authorization_signature(params, secret_key):
    # 将参数按照键进行排序
    authorization_params = sorted(params.items())
    print(authorization_params)
    # 构建待签名的字符串
    param_str = '&'.join([f"{key}={value}" for key, value in authorization_params])
    authorization_str = f"{param_str}&secret_key={secret_key}"
    # 计算MD5值作为签名
    authorization_signature = hashlib.md5(authorization_str.encode()).hexdigest()
    return authorization_signature