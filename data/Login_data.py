test_data = [
    {"user_name": "test777@qq.com", "password": "Qwe123456", "company_id": "1",
     "api_key": "897d6835-9f58-4a95-aee4-e049a714fc1d", "sign": "ff971f0c96e5bd0b2f38c46b0eb8ceee"},  # 正常场景
    {"user_name": "test124@uuf.me", "password": "Qwe123456", "company_id": "1",
     "api_key": "897d6835-9f58-4a95-aee4-e049a714fc1d", "sign": "60aeeeb98817be1d9453d18208996c88"},  # 账号错
    {"user_name": "test1247@uuf.me", "password": "Qwe1234567", "company_id": "1",
     "api_key": "897d6835-9f58-4a95-aee4-e049a714fc1d", "sign": "60aeeeb98817be1d9453d18208996c88"},  # 密码错
    {"user_name": "test1247@uuf.me", "password": "Qwe1234567", "company_id": "1",
     "api_key": "897d6835-9f58-4a95-aee4-e049a714fc1d", "sign": "60aeeeb98817be1d9453d18208996c88"},  # 账号密码错
    {"user_name": "", "password": "Qwe1234567", "company_id": "1",
     "api_key": "897d6835-9f58-4a95-aee4-e049a714fc1d", "sign": "60aeeeb98817be1d9453d18208996c88"},  # 账号null
    {"user_name": "test1247@uuf.me", "password": "", "company_id": "1",
     "api_key": "897d6835-9f58-4a95-aee4-e049a714fc1d", "sign": "60aeeeb98817be1d9453d18208996c88"},  # 密码null
    {"user_name": "test1247@uuf.me", "password": "Qwe1234567", "company_id": "",
     "api_key": "897d6835-9f58-4a95-aee4-e049a714fc1d", "sign": "60aeeeb98817be1d9453d18208996c88"},
    # company_id null
    {"user_name": "test1247@uuf.me", "password": "Qwe1234567", "company_id": "1",
     "api_key": "", "sign": "60aeeeb98817be1d9453d18208996c88"},  # api_key null
    {"user_name": "test1247@uuf.me", "password": "Qwe1234567", "company_id": "1",
     "api_key": "897d6835-9f58-4a95-aee4-e049a714fc1d", "sign": ""},  # sign null
    {"user_name": "test1247@uuf.me", "password": "Qwe1234567", "company_id": "1",
     "api_key": "897d6835-9f58-4a95-aee4-ea714fc1d", "sign": "60aeeeb98817be1d9453d18208996c88"},  # api_key错误
    {"user_name": "test1247@uuf.me", "password": "Qwe1234567", "company_id": "1",
     "api_key": "897d6835-9f58-4a95-aee4-e049a714fc1d", "sign": "60aeeeb98be1d9453d18208996c88"}  # sign错误
]

account_data = [
    {"test_data": {"请求参数写在这里"}, "msg": "断言，比如200，400，请求成功等"},  # 第一条测试用例
    {"test_data": {"请求参数写在这里"}, "msg": "断言，比如200，400，请求成功等"},  # 第二条测试用例，可以一直这样加上去
]
