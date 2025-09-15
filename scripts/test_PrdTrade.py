import pytest
import requests
import json
import sys
import smtplib
import os
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from common.config import Api1Prd
from common.get_sign import get_token, generate_signature
sys.stdout.reconfigure(encoding='utf-8')
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, root_dir)
class TestBtcc:
    def setup_class(self):
        #可交易
        params = {"user_name": "usbtcc01@uuf.me", "password": "Btcc123123", "company_id": "1",
                  "api_key": "8e0baf06-747d-4ed4-90eb-c93705d7886a",
                  "secret_key": "586c1391-80e6-4390-b274-64b20e593230"}
        self.token, self.group_id, self.account_id = get_token(params)
        self.secret_key = "586c1391-80e6-4390-b274-64b20e593230"
        self.failures = []
        # #可交易
        # params = {"user_name": "test443@uuf.me", "password": "aa123123", "company_id": "1",
        #           "api_key": "8e0baf06-747d-4ed4-90eb-c93705d7886a",
        #           "secret_key": "586c1391-80e6-4390-b274-64b20e593230"}
        # self.token, self.group_id, self.account_id = get_token(params)
        # self.secret_key = "586c1391-80e6-4390-b274-64b20e593230"
        # self.failures = []

    # def send_email(self, subject, body):
    #     sender_email = "btccapi@163.com"
    #     receiver_emails = ["binea.chen@min123.net","web_fuyun@icloud.com"]
    #     password = "OQHCFUAKKXEZGZYO"
    #     msg = MIMEMultipart()
    #     msg['From'] = sender_email
    #     msg['To'] = ", ".join(receiver_emails)
    #     msg['Subject'] = subject
    #     msg.attach(MIMEText(body, 'plain'))
    #     try:
    #         with smtplib.SMTP_SSL('smtp.163.com', 465) as server:
    #             server.login(sender_email, password)
    #             server.send_message(msg)
    #             print("发送成功")
    #     except smtplib.SMTPException as e:
    #         print(f"发送失败: {e}")
    #     except Exception as e:
    #         print(f"发送失败: {e}")
    #
    # def log_failure(self, request, response):
    #     failure_info = {
    #         "request": request.url,
    #         "response": response
    #     }
    #     self.failures.append(failure_info)
    #
    # @classmethod
    # def teardown_class(cls):
    #     if cls.failures:
    #         current_time = datetime.now().strftime("%Y.%m.%d")
    #         subject = f"[BTCC-老合约] API可能存在异常,请及时关注 - {current_time}"
    #         body = ""
    #         for failure in cls.failures:
    #             body += f"Request: {failure['request']}\nResponse: {json.dumps(failure['response'], indent=2, ensure_ascii=False)}\n\n"
    #         cls().send_email(subject, body)

    # 获取账户组信息
    def BtccApiTest_account_group(self):
        accountgroup_data = {
            "account_group_id": self.group_id,
            "token": self.token,
            "secret_key": self.secret_key
        }
        accountgroup_data = generate_signature(accountgroup_data)
        response_accountgroup = requests.get(url=Api1Prd + "/v1/config/accountgroup", params=accountgroup_data)
        response_accountgroup_data = response_accountgroup.json()
        global name
        name = response_accountgroup.json()["account_group"]["name"]
        if response_accountgroup_data.get("msg") != "successs":
            self.log_failure(response_accountgroup.request, response_accountgroup_data)
            assert False, response_accountgroup_data

    # 获取资金账户信息
    def BtccApiTest_account(self):
        account_data = {
            "token": self.token,
            "accountid": self.account_id,
            "secret_key": self.secret_key
        }
        account_data = generate_signature(account_data)
        response_account = requests.get(url=Api1Prd + "/v1/account/account", params=account_data)
        response_account_data = response_account.json()
        if response_account_data.get("code") != 0:
            self.log_failure(response_account.request, response_account_data)
            assert False, response_account_data

    # # 历史挂单记录
    # def BtccApiTest_JY_getHisOrder(self):
    #     getHisOrder_data = {"token": self.token, "pageNo": pageNo, "pageSize": pageSize, "beginTime": beginTime,
    #                         "endTime": endTime, "secret_key": self.secret_key}
    #     getHisOrder_data = generate_signature(getHisOrder_data)
    #     response_getHisOrder = requests.get(url=Api1Prd + "/v1/user/getHisOrder", params=getHisOrder_data)
    #     response_getHisOrder_data = response_getHisOrder.json()
    #     assert response_getHisOrder_data["msg"] == "SUCC", response_getHisOrder_data

    # # 历史盈亏记录
    # def BtccApiTest_JY_getProfitReport(self):
    #     getProfitReport_data = {"token": self.token, "pageNo": pageNo, "pageSize": pageSize, "beginTime": beginTime,
    #                             "endTime": endTime, "secret_key": self.secret_key}
    #     getProfitReport_data = generate_signature(getProfitReport_data)
    #     response_getProfitReport = requests.get(url=Api1Prd + "/v1/user/getProfitReport",
    #                                             params=getProfitReport_data)
    #     response_getProfitReport_data = response_getProfitReport.json()
    #     assert response_getProfitReport_data["msg"] == "SUCC", response_getProfitReport_data

    # # 资金明细记录
    # def BtccApiTest_JY_getReportDeal(self):
    #     getReportDeal_data = {"token": self.token, "pageNo": pageNo, "pageSize": pageSize, "amountType": "2",
    #                           "assetType": "2", "beginTime": beginTime, "endTime": endTime,
    #                           "secret_key": self.secret_key}
    #     getReportDeal_data = generate_signature(getReportDeal_data)
    #     response_getReportDeal = requests.get(url=Api1Prd + "/v1/user/getReportDeal", params=getReportDeal_data)
    #     response_getReportDeal_data = response_getReportDeal.json()
    #     assert response_getReportDeal_data["msg"] == "SUCC", response_getReportDeal_data

    # # 历史交易记录
    # def BtccApiTest_JY_getTradeReport(self):
    #     getTradeReport_data = {"token": self.token, "pageNo": 1, "pageSize": 10,
    #                            "secret_key": self.secret_key}
    #     getTradeReport_data = generate_signature(getTradeReport_data)
    #     response_getTradeReport = requests.get(url=Api1Prd + "/v1/user/getTradeReport", params=getTradeReport_data)
    #     response_getTradeReport_data = response_getTradeReport.json()
    #     if response_getTradeReport_data.get("msg") != "SUCC":
    #         self.log_failure(response_getTradeReport.request, response_getTradeReport_data)
    #         assert False, response_getTradeReport_data
    #
    # # 获取产品列表
    # def BtccApiTest_JY_symbol_list(self):
    #     symbol_list_data = {"account_group_id": self.group_id, "token": self.token, "secret_key": self.secret_key}
    #     symbol_list_data = generate_signature(symbol_list_data)
    #     response_symbol_list = requests.get(url=Api1Prd + "/v1/config/symbollist", params=symbol_list_data)
    #     response_symbol_list_data = response_symbol_list.json()
    #     if response_symbol_list_data.get("code") != 0 :
    #         self.log_failure(response_symbol_list.request, response_symbol_list_data)
    #         assert False, response_symbol_list_data

    # 获取产品信息
    def BtccApiTest_JY_symbol(self):
        symbol_data = {"symbol_id": 3572, "token": self.token, "secret_key": self.secret_key}
        symbol_data = generate_signature(symbol_data)
        response_symbol = requests.get(url=Api1Prd + "/v1/config/symbol", params=symbol_data)
        response_symbol_data = response_symbol.json()
        if response_symbol_data.get("code") != 0:
            self.log_failure(response_symbol.request, response_symbol_data)
            assert False, response_symbol_data

    # 获取BTCUSDT行情
    def BtccApiTest_JY_reqOnePrdPrice(self):
        response_reqOnePrdPrice = requests.get(url="https://kapi1.btloginc.com:9082/quot/reqOnePrdPrice?Symbol=BTCUSDT")
        response_reqOnePrdPrice_data = response_reqOnePrdPrice.json()
        if response_reqOnePrdPrice_data.get("code") != 0:
            self.log_failure(response_reqOnePrdPrice.request, response_reqOnePrdPrice_data)
            assert False, response_reqOnePrdPrice_data
        global price
        price = response_reqOnePrdPrice_data["data"]["Price"]

    # 开仓//BTCUSDT100x
    def BtccApiTest_JY_openposition(self):
        new_price = float(price) - 3
        new_price = price * 1.01
        openposition_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
                             "request_price": new_price, "direction": "2",
                             "symbol": name + "/BTCUSDT100x", "symbolid": 3289142, "multiple": "20",
                             "request_volume": "0.01", "refid": 123456}
        openposition_data = generate_signature(openposition_data)
        response_openposition = requests.post(url=Api1Prd + "/v1/account/openposition", params=openposition_data)
        response_openposition_data = response_openposition.json()
        if response_openposition_data.get("msg") != "order added":
            self.log_failure(response_openposition.request, response_openposition_data)
            assert False, response_openposition_data
        global id
        id = response_openposition_data["position"]["id"]

    # 仓位设置止盈止损
    def BtccApiTest_JY_updateposition(self):
        updateposition_data = {"token": self.token, "accountid": self.account_id, "id": id,
                               "symbol": name + "/BTCUSDT100x", "stop_loss": 110000,
                               "take_profit": 41000, "secret_key": self.secret_key}
        updateposition_data = generate_signature(updateposition_data)
        response_updateposition = requests.post(url=Api1Prd + "/v1/account/updateposition", params=updateposition_data)
        response_updateposition_data = response_updateposition.json()
        print(response_updateposition_data)
        # if response_updateposition_data.get("msg") != "OK":
        #     self.log_failure(response_updateposition.request, response_updateposition_data)
        #     assert False,response_updateposition_data

    # # 平仓
    # def BtccApiTest_JY_closeposition(self):
    #     closeposition_data = {"token": self.token, "accountid": self.account_id, "positionid": id,
    #                           "direction": 1, "symbol": name + "/BTCUSDT100x", "request_volume": "0.01",
    #                           "request_price": price, "secret_key": self.secret_key}
    #     closeposition_data = generate_signature(closeposition_data)
    #     response_closeposition = requests.post(url=Api1Prd + "/v1/account/closeposition", params=closeposition_data)
    #     response_closeposition_data = response_closeposition.json()
    #     if response_closeposition_data.get("code") != 0:
    #         self.log_failure(response_closeposition.request, response_closeposition_data)
    #         assert False,response_closeposition_data
    #
    #     # 获取仓位列表
    # def BtccApiTest_JY_positionlist(self):
    #     positionlist_data = {"token": self.token, "accountid": self.account_id, "pageNo": 1, "pageSize": 10,
    #                          "secret_key": self.secret_key}
    #     positionlist_data = generate_signature(positionlist_data)
    #     response_positionlist = requests.get(url=Api1Prd + "/v1/account/positionlist", params=positionlist_data)
    #     response_positionlist_data = response_positionlist.json()
    #     if response_positionlist_data.get("code") != 0:
    #         self.log_failure(response_positionlist.request, response_positionlist_data)
    #         assert False,response_positionlist_data
    #
    # # 获取当日成交
    # def BtccApiTest_JY_dealTodayList(self):
    #     dealTodayList_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key}
    #     dealTodayList_data = generate_signature(dealTodayList_data)
    #     response_dealTodayList = requests.get(url=Api1Prd + "/v1/account/dealTodayList", params=dealTodayList_data)
    #     response_dealTodayList_data = response_dealTodayList.json()
    #     if response_dealTodayList_data.get("code") != 0:
    #         self.log_failure(response_dealTodayList.request, response_dealTodayList_data)
    #         assert False,response_dealTodayList_data
    #
    # # 请求挂单
    # def BtccApiTest_JY_openpending(self):
    #     nnew_price = float(price) - 888
    #     openpending_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
    #                         "direction": "1", "symbolid": 3289142, "symbol": name + "/BTCUSDT100x",
    #                         "request_volume": "0.01", "request_price": nnew_price, "expire_type": "1", "type": 1,
    #                         "multiple": "20"}
    #     openpending_data = generate_signature(openpending_data)
    #     response_openpending = requests.post(url=Api1Prd + "/v1/account/openpending", params=openpending_data)
    #     response_openpending_data = response_openpending.json()
    #     global pendingid
    #     pendingid = response_openpending.json()["order"]["id"]
    #     if response_openpending_data.get("msg") != "order added":
    #         self.log_failure(response_openpending.request, response_openpending_data)
    #         assert False,response_openpending_data
    #
    # # 更新挂单
    # def BtccApiTest_JY_updatepending(self):
    #     nnnew_price = float(price) - 777
    #     updatepending_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
    #                           "direction": "1", "id": pendingid, "symbol": name + "/BTCUSDT100x",
    #                           "request_volume": "0.01", "request_price": nnnew_price, "expire_type": "1", "type": 1}
    #     updatepending_data = generate_signature(updatepending_data)
    #     response_updatepending = requests.post(url=Api1Prd + "/v1/account/updatepending", params=updatepending_data)
    #     response_updatepending_data = response_updatepending.json()
    #     if response_updatepending_data.get("msg") != "OK":
    #         self.log_failure(response_updatepending.request, response_updatepending_data)
    #         assert False,response_updatepending_data
    #
    # # 取消挂单
    # def BtccApiTest_JY_cancelpending(self):
    #     cancelpending_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
    #                           "id": pendingid}
    #     cancelpending_data = generate_signature(cancelpending_data)
    #     response_cancelpending = requests.post(url=Api1Prd + "/v1/account/cancelpending", params=cancelpending_data)
    #     response_cancelpending_data = response_cancelpending.json()
    #     if response_cancelpending_data.get("code") != 0:
    #         self.log_failure(response_cancelpending.request, response_cancelpending_data)
    #         assert False,response_cancelpending_data
    #
    # 获取挂单列表
    def BtccApiTest_JY_orderList(self):
        orderList_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key}
        orderList_data = generate_signature(orderList_data)
        response_orderList = requests.get(url=Api1Prd + "/v1/account/orderList", params=orderList_data)
        response_orderList_data = response_orderList.json()
        print(response_orderList_data)
        # if response_orderList_data.get("code") != 0:
        #     self.log_failure(response_orderList.request, response_orderList_data)
        #     assert False,response_orderList_data
    #
    # # 获取当日盈亏
    # def BtccApiTest_JY_profitTodayList(self):
    #     profitTodayList_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key}
    #     profitTodayList_data = generate_signature(profitTodayList_data)
    #     response_profitTodayList = requests.get(url=Api1Prd + "/v1/account/profitTodayList",
    #                                             params=profitTodayList_data)
    #     response_profitTodayList_data = response_profitTodayList.json()
    #     if response_profitTodayList_data.get("code") != 0:
    #         self.log_failure(response_profitTodayList.request, response_profitTodayList_data)
    #         assert False,response_profitTodayList_data
    #
    # # 获取BTC充币地址
    # def BtccApiTest_JY_QueryCoinAddress(self):
    #     QueryCoinAddress_data = {"token": self.token, "CurrencyCode": "BTC", "secret_key": self.secret_key}
    #     QueryCoinAddress_data = generate_signature(QueryCoinAddress_data)
    #     response_QueryCoinAddress = requests.get(url=Api1Prd + "/v1/mobi/QueryCoinAddress",
    #                                              params=QueryCoinAddress_data)
    #     response_QueryCoinAddress_data = response_QueryCoinAddress.json()
    #     if response_QueryCoinAddress_data.get("result") != 0:
    #         self.log_failure(response_QueryCoinAddress.request, response_QueryCoinAddress_data)
    #         assert False,response_QueryCoinAddress_data

# # report
# pytest.main(['--report=_report.html',
#              '--title=BtccApiTest',
#              '--desc=基于Pytest的API自动化脚本',
#              '--template=2'])
#
# if __name__ == "__main":
#     TestBtcc()