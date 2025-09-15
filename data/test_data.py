# 重置资金密码
oldFoundPassword = [
    {"test_data": "Qaz123456", "code": "OK"},
    {"test_data": "", "code": "10000"},
    {"test_data": "呼呼", "code": "1023"},
    {"test_data": "㊛囍㊒㊖☑✔☐☒✘♥", "code": "1023"},
]

# 获取BTC充币地址
QueryCoinAddress = [
    {"CurrencyCode": "BTC", "result": 0},
    {"CurrencyCode": "ETH", "result": 0},
    {"CurrencyCode": "LTC", "result": 0},
    {"CurrencyCode": "", "result": 202},
    {"CurrencyCode": "中文", "result": 208},
    {"CurrencyCode": "QQQQQQQQQQQQQQ1", "result": 204},
    {"CurrencyCode": ":@#$%!!$@", "result": 204}
]

#查询指定范围充提币记录&历史挂单记录 https://tool.lu/timestamp/
QueryInOutCoinRecord=[
    {"pageNo": 1, "pageSize": 10, "beginTime": "1640966400", "endTime": "1643558400", "result": 0},
    {"pageNo": 1, "pageSize": 10, "beginTime": "1643644800", "endTime": "1645977600", "result": 0},
    {"pageNo": 1, "pageSize": 10, "beginTime": "1643644800", "endTime": "1648656000", "result": 0},
    {"pageNo": "a", "pageSize": 10, "beginTime": "1643644800", "endTime": "1648656000", "result": 202},
    {"pageNo": 1, "pageSize": "c", "beginTime": "1643644800", "endTime": "1648656000", "result": 202},
    {"pageNo": "", "pageSize": 10, "beginTime": "1643644800", "endTime": "1648656000", "result": 202},
    {"pageNo": "", "pageSize": "", "beginTime": "1643644800", "endTime": "1648656000", "result": 202},
    {"pageNo": 1, "pageSize": 10, "beginTime": "", "endTime": "1648656000", "result": 0},
    {"pageNo": 1, "pageSize": 10, "beginTime": "1643644800", "endTime": "", "result": 0},
    {"pageNo": 1, "pageSize": 10, "beginTime": "", "endTime": "", "result": 204}
]

getHisOrder=[
    {"pageNo": 1, "pageSize": 10, "beginTime": "1640966400", "endTime": "1643558400", "code": 0},
    {"pageNo": 1, "pageSize": 10, "beginTime": "1643644800", "endTime": "1645977600", "code": 0},
    {"pageNo": 1, "pageSize": 10, "beginTime": "1643644800", "endTime": "1648656000", "code": 0},
    {"pageNo": "a", "pageSize": 10, "beginTime": "1643644800", "endTime": "1648656000", "code": 2},
    {"pageNo": 1, "pageSize": "c", "beginTime": "1643644800", "endTime": "1648656000", "code": 2},
    {"pageNo": "", "pageSize": 10, "beginTime": "1643644800", "endTime": "1648656000", "code": 2},
    {"pageNo": "", "pageSize": "", "beginTime": "1643644800", "endTime": "1648656000", "code": 2},
    {"pageNo": 1, "pageSize": 10, "beginTime": "", "endTime": "1648656000", "code": 0},
    {"pageNo": 1, "pageSize": 10, "beginTime": "1643644800", "endTime": "", "code": 0},
    {"pageNo": 1, "pageSize": 10, "beginTime": "", "endTime": "", "code": 204}
]

# 获取挂单列表&获取当日盈亏&获取资金账户信息
profitTodayList= [
    {"accountid":"39640","code": 0},
    {"accountid": "39641","code": 0},
    {"accountid": "3964000","code": 36},
    {"accountid": "中文","code": 202},
    {"accountid": "@#$%!!$@:","code": 202},
    {"accountid": "","code": 202},
]

accountgroup= [
    {"accountgroup":"44","code": 0},
    {"accountgroup": "39641","code": 4},
    {"accountgroup": "3964000","code": 4},
    {"accountgroup": "中文","code": 202},
    {"accountgroup": "@#$%!!$@:","code": 202},
    {"accountgroup": "","code": 202}

]

Symbol1 = [
    {"Symbol": "BTCUSDT", "code": 0},
    {"Symbol": "ETHUSDT", "code": 0},
    {"Symbol": "ADAUSDT", "code": 0},
]

symbolxid= [
    {"symbol_id":"3572","code": 0},
    {"symbol_id": "35722","code": 49},
    {"symbol_id": "357222","code": 49},
    {"symbol_id": "中文","code": 202},
    {"symbol_id": "@#$%!!$@:","code": 202},
    {"symbol_id": "","code": 202}

]