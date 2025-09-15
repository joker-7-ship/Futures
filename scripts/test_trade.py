"""
============================
Project:BtccUatApiTest
Address:https://www.cryptouat.com/
Author:Binea
Time:2023/7/1
============================
"""
import pytest,requests,json,sys,time
import threading
sys.stdout.reconfigure(encoding='utf-8')
from common.config import PARAMS1, secret_key1, beginTime, endTime, pageNo, pageSize, symbol_id, \
    symbol, gdid, lang, trade_username, trade_mobilePrefix, trade_password, symbolid, Api1Uat, \
    WapiUat, TapiUat
from common.get_sign import get_token, generate_signature
class TestBtcc:
    def setup_class(self):
        # # 可交易
        # params = {"user_name": "test777@uuf.me", "password": "Qwe123456", "company_id": "1",
        #           "api_key": "49a82ebd-3b67-40e6-9726-c336e05109ce",
        #           "secret_key": "c7546e4f-3633-4863-be19-11c7867a0f18"}
        # self.token, self.group_id, self.account_id = get_token(params)
        # self.secret_key = "c7546e4f-3633-4863-be19-11c7867a0f18"
        # 可交易
        params = {"user_name": "110558@min123.net", "password": "Song1234567", "company_id": "1",
                  "api_key": "d4e1d4d2-2807-45f4-81cb-dc0f14551600",
                  "secret_key": "179911d9-5ac7-4d53-a900-82d73bbdfb8d"}
        self.token, self.group_id, self.account_id = get_token(params)
        self.secret_key = "179911d9-5ac7-4d53-a900-82d73bbdfb8d"
        # # 可交易
        # params = {"user_name": "617test@gmail.com", "password": "Qwe123456", "company_id": "1",
        #           "api_key": "9c0486b7-a22a-432f-aac0-ab5ad1805c35",
        #           "secret_key": "c7a1a84b-4197-488d-adcf-d5f922cfa311"}
        # self.token, self.group_id, self.account_id = get_token(params)
        # self.secret_key = "c7a1a84b-4197-488d-adcf-d5f922cfa311"

        # self.refid = 1001
        # self.last_response_time = None
    # def send_request(self, refid):
    #     openpending_data = {
    #         "token": self.token,
    #         "accountid": self.account_id,
    #         "secret_key": self.secret_key,
    #         "direction": "1",
    #         "symbolid": 3356729,
    #         "symbol": "BTCC/USDT/TS/MM/SPC/0/A/BTCUSDT150x",
    #         "request_volume": "0.01",
    #         "expire_type": "1",
    #         "type": 3,
    #         "multiple": "20",
    #         "positionid": 10704243,
    #         "request_price": 1,
    #         "take_profit": 45001,
    #         "stop_loss": 110001,
    #         "posway": 0,
    #         "refid": refid
    #     }
    #
    #     openpending_data = generate_signature(openpending_data)  # 生成签名
    #     response_openpending = requests.post(url=Api1Uat + "/v1/account/openpending", params=openpending_data)
    #     response_openpending_data = response_openpending.json()
    #     # 打印响应数据
    #     print(f"refid: {refid}, 响应数据: {response_openpending_data}")
    #
    # def BtccApiTest_JY_openpending(self):
    #     threads = []
    #     start_refid = 100001
    #     for i in range(50):
    #         refid = start_refid + (i * 1000)
    #         thread = threading.Thread(target=self.send_request, args=(refid,))
    #         threads.append(thread)
    #         thread.start()
    #     for thread in threads:
    #         thread.join()

    def setup_method(self):
        pass
    def tearDown_method(self):
        pass
    # 获取账户组信息
    # @pytest.mark.skipif
    def BtccApiTest_JY_accountgroup(self):
        accountgroup_data = {"account_group_id": self.group_id, "token": self.token, "secret_key": self.secret_key}
        accountgroup_data = generate_signature(accountgroup_data)
        response_accountgroup = requests.get(url=Api1Uat + "/v1/config/accountgroup", params=accountgroup_data)
        response_accountgroup_data = response_accountgroup.json()
        assert response_accountgroup_data["msg"] == "successs", response_accountgroup_data
        global name
        name = response_accountgroup.json()["account_group"]["name"]

    # # 获取资金账户信息
    # def BtccApiTest_JY_account(self):
    #     account_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key}
    #     account_data = generate_signature(account_data)
    #     response_account = requests.get(url=Api1Uat + "/v1/account/account", params=account_data)
    #     response_account_data = response_account.json()
    #     assert response_account_data["code"] == 0, response_account_data
    #
    # # 历史挂单记录
    # def BtccApiTest_JY_getHisOrder(self):
    #     getHisOrder_data = {"token": self.token, "pageNo": pageNo, "pageSize": pageSize, "beginTime": beginTime,
    #                         "endTime": endTime, "secret_key": self.secret_key}
    #     getHisOrder_data = generate_signature(getHisOrder_data)
    #     response_getHisOrder = requests.get(url=Api1Uat + "/v1/user/getHisOrder", params=getHisOrder_data)
    #     response_getHisOrder_data = response_getHisOrder.json()
    #     assert response_getHisOrder_data["msg"] == "SUCC", response_getHisOrder_data
    #
    # # 历史盈亏记录
    # def BtccApiTest_JY_getProfitReport(self):
    #     getProfitReport_data = {"token": self.token, "pageNo": pageNo, "pageSize": pageSize, "beginTime": beginTime,
    #                             "endTime": endTime, "secret_key": self.secret_key}
    #     getProfitReport_data = generate_signature(getProfitReport_data)
    #     response_getProfitReport = requests.get(url=Api1Uat + "/v1/user/getProfitReport",
    #                                             params=getProfitReport_data)
    #     response_getProfitReport_data = response_getProfitReport.json()
    #     assert response_getProfitReport_data["msg"] == "SUCC", response_getProfitReport_data
    #
    # # 资金明细记录
    # def BtccApiTest_JY_getReportDeal(self):
    #     getReportDeal_data = {"token": self.token, "pageNo": pageNo, "pageSize": pageSize, "amountType": "2",
    #                           "assetType": "2", "beginTime": beginTime, "endTime": endTime,
    #                           "secret_key": self.secret_key}
    #     getReportDeal_data = generate_signature(getReportDeal_data)
    #     print(getReportDeal_data)
    #     response_getReportDeal = requests.get(url=Api1Uat + "/v1/user/getReportDeal", params=getReportDeal_data)
    #     response_getReportDeal_data = response_getReportDeal.json()
    #     assert response_getReportDeal_data["msg"] == "SUCC", response_getReportDeal_data

    # # 历史交易记录
    # def BtccApiTest_JY_getTradeReport(self):
    #     getTradeReport_data = {"token": self.token, "pageNo": pageNo, "pageSize": pageSize,
    #                            "secret_key": self.secret_key}
    #     getTradeReport_data = generate_signature(getTradeReport_data)
    #     print(getTradeReport_data)
    #     response_getTradeReport = requests.get(url=Api1Uat + "/v1/user/getTradeReport", params=getTradeReport_data)
    #     print(response_getTradeReport)
    #     response_getTradeReport_data = response_getTradeReport.json()
    #     assert response_getTradeReport_data["msg"] == "SUCC", response_getTradeReport_data
    #
    # # 获取产品列表
    # def BtccApiTest_JY_symbol_list(self):
    #     symbol_list_data = {"account_group_id": self.group_id, "token": self.token, "secret_key": self.secret_key}
    #     symbol_list_data = generate_signature(symbol_list_data)
    #     response_symbol_list = requests.get(url=Api1Uat + "/v1/config/symbollist", params=symbol_list_data)
    #     response_symbol_list_data = response_symbol_list.json()
    #     print(response_symbol_list_data)
    #     assert response_symbol_list_data["code"] == 0, response_symbol_list_data

    # # 获取产品信息
    # def BtccApiTest_JY_symbol(self):
    #     symbol_data = {"symbol_id": 7169, "token": self.token, "secret_key": self.secret_key}
    #     symbol_data = generate_signature(symbol_data)
    #     response_symbol = requests.get(url=Api1Uat + "/v1/config/symbol", params=symbol_data)
    #     response_symbol_data = response_symbol.json()
    #     print(response_symbol_data)
    #     assert response_symbol_data["code"] == 0, response_symbol_data

    # 获取BTCUSDT行情BTCC/USDT/TS/MM/SPC/0/A/DENTUSDT50x
    def BtccApiTest_JY_reqOnePrdPrice(self):
        response_reqOnePrdPrice = requests.get(url="https://kapi1.btloginc.com:9082/quot/reqOnePrdPrice?Symbol=BTCUSDT")
        response_reqOnePrdPrice_data = response_reqOnePrdPrice.json()
        assert response_reqOnePrdPrice_data["code"] == 0, response_reqOnePrdPrice_data
        global price
        price = response_reqOnePrdPrice.json()["data"]["Price"]

    # 开仓//BTCUSDT100x
    def BtccApiTest_JY_openposition(self):
        new_price = float(price) - 10.0
        openposition_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
                             "request_price": new_price, "direction": "2",
                             "symbol": name + "/BTCUSDT150x", "symbolid": symbolid, "multiple": "20",
                             "request_volume": "0.01","posway":2}
        # openposition_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
        #                      "request_price": 50000, "direction": "1",
        #                      "symbol": name + "/BTCUSDT150x", "symbolid": symbolid, "multiple": "20",
        #                      "request_volume": "0.01"}
        # openposition_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
        #                      "request_price": price, "direction": "1",
        #                      "symbol": "BTCC/USDT/TS/MM/SPC/0/A/BTCUSDT150x", "symbolid": symbolid, "multiple": "20",
        #                      "request_volume": "0.01"}
        # openposition_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
        #                      "request_price": new_price, "direction": "1",
        #                      "symbol": "BTCC/USDT/TS/MM/SPC/0/A/XRPUSDT20x", "symbolid": "3422005", "multiple": "20",
        #                      "request_volume": "200","take_profit": 3}
        openposition_data = generate_signature(openposition_data)
        print(openposition_data)
        response_openposition = requests.post(url=Api1Uat + "/v1/account/openposition", params=openposition_data)
        response_openposition_data = response_openposition.json()
        print(response_openposition_data)
        assert response_openposition_data["msg"] == "order added", response_openposition_data
        global id
        id = response_openposition.json()["position"]["id"]
    # #
    # # opensltp_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,"symbol": "BTCC/USDT/TS/MM/SPC/0/A/XRPUSDT20x",
    # #                     "request_volume": "100","positionid": 10704816,"multiple": "20" , "refid":123, "take_profit":3,"stop_loss": 1}
    # # 创建止盈止损订单
    # def BtccApiTest_JY_opensltp(self):
    #     opensltp_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,"symbol": "BTCC/USDT/TS/MM/SPC/0/A/BTCUSDT150x",
    #                         "request_volume": "0.01","positionid": 10704816,"multiple": "20" , "refid":123, "take_profit":1167891,"stop_loss": 41678}
    #     opensltp_data = generate_signature(opensltp_data)
    #     print(opensltp_data)
    #     response_opensltp = requests.post(url=Api1Uat + "/v1/account/opensltp", params=opensltp_data)
    #     response_opensltp_data = response_opensltp.json()
    #     print(response_opensltp_data)
    #     assert response_opensltp_data["code"] == 0, response_opensltp_data

    # # 仓位设置止盈止损//stop_loss止损,take_profit止盈
    # def BtccApiTest_JY_updateposition(self):
    #     updateposition_data = {"token": self.token, "accountid": self.account_id, "id": id,
    #                            "symbol": name + "/BTCUSDT100x", "stop_loss": 110000,
    #                            "take_profit": 41000, "secret_key": self.secret_key}
    #     print(updateposition_data)
    #     updateposition_data = generate_signature(updateposition_data)
    #     response_updateposition = requests.post(url=Api1Uat + "/v1/account/updateposition", params=updateposition_data)
    #     response_updateposition_data = response_updateposition.json()
    #     print(response_updateposition_data)
    #     assert response_updateposition_data["msg"] == "OK", response_updateposition_data

    # # 平仓//行情变动太快，不一定能成功
    # def BtccApiTest_JY_closeposition(self):
    #     # pnew_price = float(price) - 3
    #     # closeposition_data = {"token": self.token, "accountid": self.account_id, "positionid": 10375339, "direction": 2,
    #     #                       "symbol": "BTCC/USDT/TS/MM/SPC/0/A/BTCUSDT150x", "request_volume": "0.01", "request_price ": price,
    #     #                       "secret_key": self.secret_key}
    #     closeposition_data = {"token": self.token, "accountid": self.account_id, "positionid": 10375339, "direction": 2,
    #                           "symbol": name + "/BTCUSDT150x", "request_volume": "0.01", "request_price ": price,
    #                           "secret_key": self.secret_key}
    #     closeposition_data = generate_signature(closeposition_data)
    #     response_closeposition = requests.post(url=Api1Uat + "/v1/account/closeposition", params=closeposition_data)
    #     response_closeposition_data = response_closeposition.json()
    #     print(response_closeposition_data)
    # #
    # # 获取仓位列表
    # def BtccApiTest_JY_positionlist(self):
    #     positionlist_data = {"token": self.token, "accountid": self.account_id, "pageNo": pageNo, "pageSize": pageSize,
    #                          "secret_key": self.secret_key}
    #     positionlist_data = generate_signature(positionlist_data)
    #     response_positionlist = requests.get(url=Api1Uat + "/v1/account/positionlist", params=positionlist_data)
    #     print(response_positionlist)
    #     response_positionlist_data = response_positionlist.json()
    #     print(response_positionlist_data)
    #     assert response_positionlist_data["code"] == 0, response_positionlist_data
    # # #
    # # 获取当日成交
    # def BtccApiTest_JY_dealTodayList(self):
    #     dealTodayList_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key}
    #     dealTodayList_data = generate_signature(dealTodayList_data)
    #     response_dealTodayList = requests.get(url=Api1Uat + "/v1/account/dealTodayList", params=dealTodayList_data)
    #     response_dealTodayList_data = response_dealTodayList.json()
    #     print(response_dealTodayList_data)
    #     assert response_dealTodayList_data["code"] == 0, response_dealTodayList_data
    #
    # #
    # # # 请求挂单 #type=5市价止盈止损,4市价止盈止损,3限价平仓,2停损开仓,1限价开仓,direction=1买,2卖
    # def BtccApiTest_JY_openpending(self):
    #         # nnew_price = float(price) - 100
    #         # openpending_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
    #         #                     "direction": "1",
    #         #                     "symbolid": symbolid, "symbol":name + "/BTCUSDT150x",
    #         #                     "request_volume": "0.01", "request_price": nnew_price, "expire_type": "1", "type": 1,"multiple":"20"}
    #         # openpending_data = {"token": self.token, "accountid": self.account_id,"refid":654321, "secret_key": self.secret_key,
    #         #                     "direction": "1",
    #         #                     "symbolid": symbolid, "symbol": "BTCC/USDT/TS/MM/SPC/0/A/BTCUSDT150x",
    #         #                     "request_volume": "0.02", "request_price": nnew_price, "expire_type": "1", "type": 1,"multiple":"20"}
    #         # openpending_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
    #         #                     "direction": "2",
    #         #                     "symbolid": 3356729, "symbol": "BTCC/USDT/TS/MM/SPC/0/A/BTCUSDT150x",
    #         #                     "request_volume": "0.01", "expire_type": "1", "type": 2,"multiple":"20","positionid":10704217, "request_price": 80000,
    #         #                     "take_profit":45001,"stop_loss":110001,"posway":0}
    #         openpending_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
    #                             "direction": "2",
    #                             "symbolid": 3422005, "symbol": "GWFX/USDT/GTS/MM/SPC/0/A/XRPUSDT20x",
    #                             "request_volume": "100", "request_price": 2.7772, "type": 4,"multiple":"20","positionid":10708547,"profit_loss_type":1, 'stop_loss': 0.001, 'take_profit': 100}
    #         # openpending_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
    #         #                     "direction": "1",
    #         #                     "symbolid": 3356729, "symbol": "BTCC/USDT/TS/MM/SPC/0/A/BTCUSDT150x",
    #         #                     "request_volume": "0.01", "request_price": 90000, "type": 1,
    #         #                     "multiple": "20", "take_profit": 1167891, "stop_loss": 41678}
    #         openpending_data = generate_signature(openpending_data)
    #         print(openpending_data)
    #         response_openpending = requests.post(url=Api1Uat + "/v1/account/openpending", params=openpending_data)
    #         response_openpending_data = response_openpending.json()
    #         print(response_openpending_data)
    #         assert response_openpending_data["msg"] == "order added", response_openpending_data
    #         global pendingid
    #         pendingid = response_openpending.json()["order"]["id"]

    # # 请求挂单 压测用
    # def BtccApiTest_JY_openpending(self):
    #     for _ in range(100):
    #         openpending_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
    #                             "direction": "1",
    #                             "symbolid": 3356729, "symbol": "BTCC/USDT/TS/MM/SPC/0/A/BTCUSDT150x",
    #                             "request_volume": "0.01", "expire_type": "1", "type": 3, "multiple": "20",
    #                             "positionid": 10704243, "request_price": 1,
    #                             "take_profit": 45001, "stop_loss": 110001, "posway": 0, "refid": self.refid}
    #         openpending_data = generate_signature(openpending_data)
    #         current_time = time.time()
    #         response_openpending = requests.post(url=Api1Uat + "/v1/account/openpending", params=openpending_data)
    #         response_openpending_data = response_openpending.json()
    #         if self.last_response_time is not None:
    #             interval_time = (current_time - self.last_response_time) * 1000  # 计算上次响应到本次响应的时间（毫秒）
    #             print(f"间隔: {interval_time:.2f} ms")
    #         self.last_response_time = current_time
    #         print(response_openpending_data)
    #         self.refid += 1
    #         time.sleep(0.001)  # 等待 5 毫秒

    # # 更新挂单/account/updatepending
    # def BtccApiTest_JY_updatepending(self):
    #     nnnew_price = float(price) - 50
    #     # updatepending_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
    #     #                       "direction": "1",
    #     #                       "id": pendingid, "symbol": name + "/BTCUSDT150x",
    #     #                       "request_volume": "0.01", "request_price": nnnew_price, "expire_type": "1", "type": 1}
    #     updatepending_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
    #                           "direction": "1",
    #                           "id": pendingid, "refid":65403201,"symbol": "BTCC/USDT/TS/MM/SPC/0/A/BTCUSDT150x",
    #                           "request_volume": "0.02", "request_price": nnnew_price, "expire_type": "1", "type": 1}
    #     updatepending_data = generate_signature(updatepending_data)
    #     response_updatepending = requests.post(url=Api1Uat + "/v1/account/updatepending", params=updatepending_data)
    #     response_updatepending_data = response_updatepending.json()
    #     print(response_updatepending_data)
    #     assert response_updatepending_data["msg"] == "OK", response_updatepending_data
    #
    # # 取消28888挂单
    # def BtccApiTest_JY_cancelpending(self):
    #     cancelpending_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key,
    #                           "id": pendingid}
    #     cancelpending_data = generate_signature(cancelpending_data)
    #     response_cancelpending = requests.post(url=Api1Uat + "/v1/account/cancelpending", params=cancelpending_data)
    #     response_cancelpending_data = response_cancelpending.json()
    #     assert response_cancelpending_data["code"] == 0, response_cancelpending_data
    #
    # # 获取挂单列表
    # def BtccApiTest_JY_orderList(self):
    #     orderList_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key}
    #     orderList_data = generate_signature(orderList_data)
    #     response_orderList = requests.get(url=Api1Uat + "/v1/account/orderList", params=orderList_data)
    #     response_orderList_data = response_orderList.json()
    #     assert response_orderList_data["code"] == 0, response_orderList_data
    #
    # # 获取当日盈亏
    # def BtccApiTest_JY_profitTodayList(self):
    #     profitTodayList_data = {"token": self.token, "accountid": self.account_id, "secret_key": self.secret_key}
    #     profitTodayList_data = generate_signature(profitTodayList_data)
    #     response_profitTodayList = requests.get(url=Api1Uat + "/v1/account/profitTodayList",
    #                                             params=profitTodayList_data)
    #     response_profitTodayList_data = response_profitTodayList.json()
    #     assert response_profitTodayList_data["code"] == 0, response_profitTodayList_data
    #
    # # 获取BTC充币地址
    # def BtccApiTest_JY_QueryCoinAddress(self):
    #     QueryCoinAddress_data = {"token": self.token, "CurrencyCode": "BTC", "secret_key": self.secret_key}
    #     QueryCoinAddress_data = generate_signature(QueryCoinAddress_data)
    #     response_QueryCoinAddress = requests.get(url=Api1Uat + "/v1/mobi/QueryCoinAddress",
    #                                              params=QueryCoinAddress_data)
    #     response_QueryCoinAddress_data = response_QueryCoinAddress.json()
    #     assert response_QueryCoinAddress_data["result"] == 0, response_QueryCoinAddress_data
    #
    # # 查询指定范围充提币记录---CoinType=0充1提
    # def BtccApiTest_JY_QueryInOutCoinRecord(self):
    #     QueryInOutCoinRecord_data = {"token": self.token, "pageNo": pageNo, "pageSize": pageSize, "CoinType": "0",
    #                                  "beginTime": beginTime, "endTime": endTime, "secret_key": self.secret_key}
    #     QueryInOutCoinRecord_data = generate_signature(QueryInOutCoinRecord_data)
    #     response_QueryInOutCoinRecord = requests.get(url=Api1Uat + "/v1/mobi/QueryInOutCoinRecord",
    #                                                  params=QueryInOutCoinRecord_data)
    #     response_QueryInOutCoinRecord_data = response_QueryInOutCoinRecord.json()
    #     assert response_QueryInOutCoinRecord_data["result"] == 0, response_QueryInOutCoinRecord_data
    #
    # #登录提取token
    # def BtccApiTest_QT_login(self):
    #     login_Header = {"callType": "app"}
    #     login_data = {"username":trade_username,"mobilePrefix":trade_mobilePrefix,"password":trade_password,"lang":lang}
    #     response_login = requests.post(url=TapiUat + "/v2/user/login",headers=login_Header,json=login_data)
    #     response_login_data = response_login.json()
    #     assert response_login_data["code"] == "OK", response_login_data
    #     global trade_token
    #     trade_token =  response_login.json()["data"]["token"]
    #
    # #代付通道查询,状态码有哪些？
    # def BtccApiTest_QT_queryWithdrawChannel(self):
    #     queryWithdrawChannel_Header = {"token": trade_token, "lang":lang,"callType": "app"}
    #     response_queryWithdrawChannel = requests.post(url=TapiUat + "/v2/withdraw/queryWithdrawChannel_670",
    #                                                  headers=queryWithdrawChannel_Header)
    # #获取用户账户的基本信息//这里会返回gts2CustomerId
    # def BtccApiTest_QT_getAccountBaseInfo(self):
    #     getAccountBaseInfo_Header = {"token": trade_token, "lang":lang,"callType": "app"}
    #     response_getAccountBaseInfo = requests.post(url=TapiUat + "/v2/user/getAccountBaseInfo",
    #                                                  headers=getAccountBaseInfo_Header)
    #     response_getAccountBaseInfo_data = response_getAccountBaseInfo.json()
    #     assert response_getAccountBaseInfo_data["code"] == "OK", response_getAccountBaseInfo_data
    #
    # # 获取用户资产信息
    # def BtccApiTest_QT_getUserAssert(self):
    #     getUserAssert_Header = {"token": trade_token, "lang":lang,"callType": "app"}
    #     response_getUserAssert = requests.post(url=TapiUat + "/v2/person/getUserAssert_751",
    #                                                  headers=getUserAssert_Header,json={"twoJoinCode": "USDTCNY"})
    #     response_getUserAssert_data = response_getUserAssert.json()
    #     assert response_getUserAssert_data["code"] == "OK", response_getUserAssert_data
    #
    # # 获取邀请码
    # def BtccApiTest_QT_getInviteCode(self):
    #     getInviteCode_Header = {"token": trade_token, "lang":lang,"callType": "app"}
    #     response_getInviteCode = requests.get(url=TapiUat + "/v2/recommend/getInviteCode",headers=getInviteCode_Header)
    #     response_getInviteCode_data = response_getInviteCode.json()
    #     assert response_getInviteCode_data["code"] == "OK", response_getInviteCode_data
    #
    # # 邀请好友列表
    #
    #
    # # 查询产品推荐信息
    # def BtccApiTest_QT_queryProductRecommend(self):
    #     queryProductRecommend_Header = {"token": trade_token, "lang":lang,"callType": "app"}
    #     response_queryProductRecommend = requests.post(url=TapiUat + "/public/product/queryProductRecommend",
    #                                                  headers=queryProductRecommend_Header,json={"appid": "GW"})
    #     response_queryProductRecommend_data = response_queryProductRecommend.json()
    #     assert response_queryProductRecommend_data["msg"] == "success", response_queryProductRecommend_data
    #
    # #查询未读消息数量
    # def BtccApiTest_QT_unreadMsgCount(self):
    #     unreadMsgCount_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     response_unreadMsgCount = requests.post(url=TapiUat + "/v2/msg/unreadMsgCount",
    #                                            headers=unreadMsgCount_Header)
    #     response_unreadMsgCount_data = response_unreadMsgCount.json()
    #     assert response_unreadMsgCount_data["code"] == "OK", response_unreadMsgCount_data
    #
    # # 获取未读消息列表
    # def BtccApiTest_QT_unreadMsgList(self):
    #     unreadMsgList_Header = {"token": trade_token, "lang":lang,"callType": "app"}
    #     response_unreadMsgList = requests.post(url=TapiUat + "/v2/msg/unreadMsgList",
    #                                                  headers=unreadMsgList_Header,json={})
    #     response_unreadMsgList_data = response_unreadMsgList.json()
    #     assert response_unreadMsgList_data["code"] == "OK", response_unreadMsgList_data
    #
    # #期货交易信息
    # def BtccApiTest_QT_futures(self):
    #     response_futures = requests.get(url=TapiUat + "/api/futures")
    #
    # #获取mis的web配置
    # def BtccApiTest_QT_getFoParamConfig(self):
    #     getFoParamConfig_Header = {"token": trade_token, "lang":lang,"callType": "app"}
    #     response_getFoParamConfig = requests.get(url=TapiUat + "/v2/common/getFoParamConfig")
    #     response_getFoParamConfig_data = response_getFoParamConfig.json()
    #     assert response_getFoParamConfig_data["code"] == "OK", response_getFoParamConfig_data
    #
    # # 获取所有数字货币的信息
    # def BtccApiTest_QT_getAllCurrencyInfo(self):
    #     getAllCurrencyInfo_Header = {"token": trade_token, "lang":lang,"callType": "app"}
    #     response_getAllCurrencyInfo = requests.get(url=TapiUat + "/v2/common/getAllCurrencyInfo",headers=getAllCurrencyInfo_Header)
    #     response_getAllCurrencyInfo_data = response_getAllCurrencyInfo.json()
    #     assert response_getAllCurrencyInfo_data["code"] == "OK", response_getAllCurrencyInfo_data
    #
    # #getUserInfo
    # def BtccApiTest_QT_getUserInfo(self):
    #     getUserInfo_Header = {"token": trade_token, "lang":lang,"callType": "app"}
    #     response_getUserInfo = requests.get(url=WapiUat + "/social-api/user/getUserInfo",headers=getUserInfo_Header)
    #     response_getUserInfo_data = response_getUserInfo.json()
    #     formatted_getUserInfo_data = json.dumps(response_getUserInfo_data, indent=4,ensure_ascii=False)
    #     assert response_getUserInfo_data["code"] == 200, response_getUserInfo_data
    #
    # # 获取VIP等级条件列表
    # def BtccApiTest_QT_getVipLevelConditionList(self):
    #     getVipLevelConditionList_Header = {"token": trade_token, "lang":lang,"callType": "app"}
    #     response_getVipLevelConditionList = requests.get(url=TapiUat + "/v2/common/getVipLevelConditionList",headers=getVipLevelConditionList_Header)
    #     response_getVipLevelConditionList_data = response_getVipLevelConditionList.json()
    #     assert response_getVipLevelConditionList_data["code"] == "OK", response_getVipLevelConditionList_data
    #
    # # 获取KYC信息
    # def BtccApiTest_QT_queryKycInfo_7_5_1(self):
    #     queryKycInfo_7_5_1_Header = {"token": trade_token, "lang":lang,"callType": "app"}
    #     response_queryKycInfo_7_5_1 = requests.post(url=TapiUat + "/v2/user/queryKycInfo_7_5_1",headers=queryKycInfo_7_5_1_Header)
    #     response_queryKycInfo_7_5_1_data = response_queryKycInfo_7_5_1.json()
    #     assert response_queryKycInfo_7_5_1_data["code"] == "OK", response_queryKycInfo_7_5_1_data
    #
    # # 获取VIP活跃状态
    # def BtccApiTest_QT_vipActivity(self):
    #     vipActivity_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     response_vipActivity = requests.get(url=TapiUat + "/v2/vipActivity/status", headers=vipActivity_Header)
    #     response_vipActivity_data = response_vipActivity.json()
    #     assert response_vipActivity_data["code"] == "OK", response_vipActivity_data
    #
    # # 查充币记录
    # def BtccApiTest_QT_queryCoinRecord(self):
    #     queryCoinRecord_Header = {"token": trade_token, "lang":lang,"callType": "app"}
    #     queryCoinRecordjson={
    #                 "index": 1,
    #                   "pageSize": 10,
    #                   "beginTime": "2023-06-01",
    #                   "endTime": "2023-07-01",
    #                   "coinType": 1
    #                 }
    #     response_queryCoinRecord = requests.post(url=TapiUat + "/v2/coin/queryCoinRecord",
    #                                             headers=queryCoinRecord_Header,json=queryCoinRecordjson)
    #     response_queryCoinRecord_data = response_queryCoinRecord.json()
    #     assert response_queryCoinRecord_data["code"] == "OK", response_queryCoinRecord_data
    #
    # # 查询虚拟货币信息
    # def BtccApiTest_QT_queryCoinCurrencyInfo(self):
    #     queryCoinCurrencyInfo_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     response_queryCoinCurrencyInfo = requests.post(url=TapiUat + "/v2/coin/queryCoinCurrencyInfo_7_5_1",
    #                                                   headers=queryCoinCurrencyInfo_Header)
    #     response_queryCoinCurrencyInfo_data = response_queryCoinCurrencyInfo.json()
    #     assert response_queryCoinCurrencyInfo_data["code"] == "OK", response_queryCoinCurrencyInfo_data
    #
    # # 获取货币图标url配置
    # def BtccApiTest_QT_childtypeByCode(self):
    #     childtypeByCode_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     response_childtypeByCode = requests.get(url="https://www.cryptouat.com/news/v2/childtypeByCode/Coin_icon?lang=en_US",
    #                                             headers=childtypeByCode_Header)
    #     response_childtypeByCode_data = response_childtypeByCode.json()
    #     assert response_childtypeByCode_data["code"] == 200, response_childtypeByCode_data
    #
    # # 获取支持语言列表
    # def BtccApiTest_QT_supportLang(self):
    #     supportLang_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     response_supportLang = requests.post(url="https://www.cryptouat.com/social-api/user/supportLang", headers=supportLang_Header)
    #     response_supportLang_data = response_supportLang.json()
    #     assert response_supportLang_data["code"] == 200, response_supportLang_data
    #
    # # 查询存款提案
    # def BtccApiTest_QT_queryDepositProposal(self):
    #     queryDepositProposal_Header = {"token": trade_token, "lang":lang,"callType": "app"}
    #     queryDepositProposaljson={
    #                               "beginDate": "2023-05-29T08:51:06.549Z",
    #                               "endDate": "2023-06-28T08:51:06.549Z",
    #                               "pageSize": 10,
    #                               "pageNo": 1
    #                             }
    #     response_queryDepositProposal = requests.post(url=WapiUat + "/v2/deposit/queryDepositProposal",
    #                                                  headers=queryDepositProposal_Header,json=queryDepositProposaljson)
    #     response_queryDepositProposal_data = response_queryDepositProposal.json()
    #     assert response_queryDepositProposal_data["code"] == "OK", response_queryDepositProposal_data
    #
    # # 获取买币支付方式,30008维护，
    # def BtccApiTest_QT_queryDepositInfo(self):
    #     queryDepositInfo_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     response_queryDepositInfo = requests.post(url=WapiUat + "/v2/deposit/queryDepositInfo_700",
    #                                              headers=queryDepositInfo_Header)
    #     response_queryDepositInfo_data = response_queryDepositInfo.json()
    #     assert response_queryDepositInfo_data["code"] == "OK", response_queryDepositInfo_data
    #
    # # 获取资产认证信息
    # def BtccApiTest_QT_getAssetAuth(self):
    #     getAssetAuth_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     response_getAssetAuth = requests.get(url=WapiUat + "/v2/coin/getAssetAuth", headers=getAssetAuth_Header)
    #     response_getAssetAuth_data = response_getAssetAuth.json()
    #     assert response_getAssetAuth_data["code"] == "OK", response_getAssetAuth_data
    #
    # # 获取活动设置信息
    # def BtccApiTest_QT_getActivitySetting(self):
    #     getActivitySetting_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     response_getActivitySetting = requests.post(url=WapiUat + "/v2/deposit/getActivitySetting",
    #                                                headers=getActivitySetting_Header)
    #     response_getActivitySetting_data = response_getActivitySetting.json()
    #     assert response_getActivitySetting_data["code"] == "OK", response_getActivitySetting_data
    #
    # # 获取账户列表
    # def BtccApiTest_QT_accountlist(self):
    #     accountlist_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     response_accountlist = requests.get(url=WapiUat + "/v1/account/accountlist?", headers=accountlist_Header,params={"userid":"14150","token": trade_token})
    #     response_accountlist_data = response_accountlist.json()
    #     assert response_accountlist_data["code"] == 206, response_accountlist_data
    #
    # # 获取分组列表
    # def BtccApiTest_QT_grouplist(self):
    #     grouplist_Header = {"token": trade_token, "lang": "en_US","callType": "app"}
    #     response_grouplist = requests.get(url=WapiUat + "/v1/config/grouplist?", headers=grouplist_Header,params={"userid":"14150","token": trade_token})
    #     response_grouplist_data = response_grouplist.json()
    #     assert response_grouplist_data["code"] == 206, response_grouplist_data
    #     # global account_group_id
    #     # account_group_id = response_grouplist.json()["groups"][0]["id"]
    #
    # # 获取产品列表
    # def BtccApiTest_QT_symbollist(self):
    #     symbollist_Header = {"token": trade_token, "lang": "en_US","callType": "app"}
    #     response_symbollist = requests.get(url=WapiUat + "/v1/config/symbollist?", headers=symbollist_Header,params={"account_group_id":"44","token": trade_token})
    #     response_symbollist_data = response_symbollist.json()
    #     formatted_symbollist_data = json.dumps(response_symbollist_data, indent=4)
    #
    #
    # # 出售审核规则文案
    # def BtccApiTest_QT_withdraws(self):
    #     response_withdraws = requests.get(url=WapiUat + "/news/v2/typeByCodes/withdraws?lang=zh_CN",params={"lang":lang})
    #     response_withdraws_data = response_withdraws.json()
    #
    # # 出售到账时间文案
    # def BtccApiTest_QT_delivery_time(self):
    #     response_delivery_time = requests.get(url=WapiUat + "/news/v2/typeByCodes/delivery_time?lang=zh_CN",params={"lang":lang})
    #     response_delivery_time_data = response_delivery_time.json()
    #
    # # 网站底部链接
    # def BtccApiTest_QT_services(self):
    #     response_services = requests.get(url=WapiUat + "/news/v2/typeByCodes/services?lang=zh_CN",params={"lang":lang})
    #     response_services_data = response_services.json()
    #     assert response_services_data["code"] == 200, response_services_data
    #
    # # 网站底部文案
    # def BtccApiTest_QT_homepage_agreement(self):
    #     response_homepage_agreement = requests.get(
    #         url=WapiUat + "/news/v2/typeByCodes/homepage_agreement?lang=zh_CN", params={"lang": lang})
    #     response_homepage_agreement_data = response_homepage_agreement.json()
    #
    # #LOGO集合
    # def BtccApiTest_QT_patterns_logos(self):
    #     response_patterns_logos = requests.get(url=WapiUat + "/news/v2/typeByCodes/patterns_logos?lang=zh_CN",params={"lang":lang})
    #     response_patterns_logos_data = response_patterns_logos.json()
    #     assert response_patterns_logos_data["code"] == 200, response_patterns_logos_data
    #
    # #枚举取消提现请求的原因
    # def BtccApiTest_QT_CancelWithdrawReasonType(self):
    #     CancelWithdrawReasonType_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     response_CancelWithdrawReasonType = requests.get(url=WapiUat + "/v2/common/getDictByNames?",headers=CancelWithdrawReasonType_Header,params={"names":"CancelWithdrawReasonType"})
    #     response_CancelWithdrawReasonType_data = response_CancelWithdrawReasonType.json()
    #     assert response_CancelWithdrawReasonType_data["code"] == "OK", response_CancelWithdrawReasonType_data
    #
    # #records_690
    # def BtccApiTest_QT_records(self):
    #     records_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     recordsjson = {
    #                         "pageNo": str(1),
    #                         "pageSize": str(10),
    #                         "beginTime": "2001-01-01",
    #                         "endTime": "2023-06-29"
    #                     }
    #     response_records = requests.post(url=WapiUat + "/v2/withdraw/records_690",headers=records_Header,json=recordsjson)
    #     response_records_data = response_records.json()
    #     assert response_records_data["code"] == "OK", response_records_data
    #
    # #取款通道查询
    # def BtccApiTest_channel(self):
    #     channel_Header = {"token": trade_token, "lang": "zh_CN","callType": "app"}
    #     response_channel = requests.post(url=WapiUat + "/v2/withdraw/channel730",headers=channel_Header)
    #     response_channel_data = response_channel.json()
    #     formatted_channel_data = json.dumps(response_channel_data, indent=4)
    #
    # #获取特定加密货币在过去24小时内的提币总量
    # def BtccApiTest_QT_getCoinOut24hAmount(self):
    #     getCoinOut24hAmount_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     getCoinOut24hAmountjson = {
    #                                   "transferUsdt": "true",
    #                                   "payCurrency": "USDT"
    #                                 }
    #     response_getCoinOut24hAmount = requests.post(url=WapiUat + "/v2/coin/getCoinOut24hAmount",headers=getCoinOut24hAmount_Header,json=getCoinOut24hAmountjson)
    #     response_getCoinOut24hAmount_data = response_getCoinOut24hAmount.json()
    #     assert response_getCoinOut24hAmount_data["code"] == "OK", response_getCoinOut24hAmount_data
    #
    # # 获取委托列表
    # def BtccApiTest_QT_entrustRecordAjax(self):
    #     entrustRecordAjax_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     entrustRecordAjaxjson =  {
    #                                 "pageSize": 10,
    #                                 "beginTime": "2023-01-05",
    #                                 "endTime": "2023-07-05",
    #                                 "pageNo": 1,
    #                                 "lang": "zh_CN",
    #                                 "contractType": 3,
    #                             }
    #     response_entrustRecordAjax = requests.post(url=WapiUat + "/v2/tradedReport/entrustRecordAjax",headers=entrustRecordAjax_Header,json=entrustRecordAjaxjson)
    #     response_entrustRecordAjax_data = response_entrustRecordAjax.json()
    #     assert response_entrustRecordAjax_data["code"] == "OK", response_entrustRecordAjax_data
    #
    # # 查询数字货币提现信息
    # def BtccApiTest_QT_getCoinOutInfo(self):
    #     getCoinOutInfo_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     getCoinOutInfojson = {"currencyType":"USDT"}
    #     response_getCoinOutInfo = requests.post(url=WapiUat + "/v2/coin/getCoinOutInfo_7_5_1",headers=getCoinOutInfo_Header,json=getCoinOutInfojson)
    #     response_getCoinOutInfo_data = response_getCoinOutInfo.json()
    #     assert response_getCoinOutInfo_data["code"] == "OK", response_getCoinOutInfo_data
    #
    # # 获取九宫格导航配置
    # def BtccApiTest_QT_getNavigateList(self):
    #     getNavigateList_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     getNavigateListjson = {"lang":"zh_CN"}
    #     response_getNavigateList = requests.post(url=TapiUat + "/v2/common/getNavigateList",headers=getNavigateList_Header,json=getNavigateListjson)
    #     response_getNavigateList_data = response_getNavigateList.json()
    #     assert response_getNavigateList_data["code"] == "OK", response_getNavigateList_data
    #
    # # 获取设备信息列表
    # def BtccApiTest_QT_getCustomerDeviceList(self):
    #     getCustomerDeviceList_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     response_getCustomerDeviceList = requests.get(url=TapiUat + "/v2/person/getCustomerDeviceList",headers=getCustomerDeviceList_Header)
    #     response_getCustomerDeviceList_data = response_getCustomerDeviceList.json()
    #     assert response_getCustomerDeviceList_data["code"] == "OK", response_getCustomerDeviceList_data
    #
    # # 校验资金密码
    # def BtccApiTest_QT_checkFoundPassword(self):
    #     checkFoundPassword_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     checkFoundPassword_json = {"oldFoundPassword": "Qaz123456"}
    #     response_checkFoundPassword = requests.post(url=TapiUat + "/v2/user/checkFoundPassword",headers=checkFoundPassword_Header,json=checkFoundPassword_json)
    #     response_checkFoundPassword_data = response_checkFoundPassword.json()
    #     assert response_checkFoundPassword_data["code"] == "OK", response_checkFoundPassword_data
    #
    # # 查询提币常用地址
    # def BtccApiTest_QT_getOutCoinAddress(self):
    #     getOutCoinAddress_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     response_getOutCoinAddress = requests.get(url=TapiUat + "/v2/coin/getOutCoinAddress?lang=zh_CN",headers=getOutCoinAddress_Header)
    #     response_getOutCoinAddress_data = response_getOutCoinAddress.json()
    #     assert response_getOutCoinAddress_data["code"] == "OK", response_getOutCoinAddress_data
    #
    # # 获取闪兑配置信息
    # def BtccApiTest_QT_queryExchangeConfigList(self):
    #     queryExchangeConfigList_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     queryExchangeConfigList_json ={"exchangeType": 0, "currencyCode": "ADA", "lang": "zh_CN"}
    #     response_queryExchangeConfigList = requests.post(url=TapiUat + "/v2/exchange/queryExchangeConfigList",
    #                                                      headers=queryExchangeConfigList_Header,json=queryExchangeConfigList_json)
    #     response_queryExchangeConfigList_data = response_queryExchangeConfigList.json()
    #     assert response_queryExchangeConfigList_data["code"] == "OK", response_queryExchangeConfigList_data

    # # 获取USDT对应的法币集合
    # def BtccApiTest_QT_getCurrencyBySourceCurrency(self):
    #         getCurrencyBySourceCurrency_Header = {"token": trade_token, "lang": lang, "callType": "app"}
    #         response_getCurrencyBySourceCurrency = requests.post(
    #             url=WapiUat + "/v2/common/getCurrencyBySourceCurrency", headers=getCurrencyBySourceCurrency_Header)
    #         response_getCurrencyBySourceCurrency_data = response_getCurrencyBySourceCurrency.json()
    #         assert response_getCurrencyBySourceCurrency_data["code"] == "OK", response_getCurrencyBySourceCurrency_data
    #
    # # 游客获取资金费率
    # def BtccApiTest_QT_getFundrate(self):
    #     getFundrate_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     getFundrate_json = {"symbol": "XRPUSDT"}
    #     response_getFundrate = requests.post(url=TapiUat + "/v2/symbol/getFundrate",headers=getFundrate_Header,json=getFundrate_json)
    #     response_getFundrate_data = response_getFundrate.json()
    #     assert response_getFundrate_data["code"] == "OK", response_getFundrate_data
    #
    # # 资金费率修改记录
    # def BtccApiTest_QT_getFundrateLog(self):
    #     getFundrateLog_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     getFundrateLog_json = {"symbolId": "603","startTime": "2020-01-01 10:00:00","endTime": "2023-10-10 00:00:00"}
    #     response_getFundrateLog = requests.post(url=TapiUat + "/v2/symbol/getFundrateLog",headers=getFundrateLog_Header,json=getFundrateLog_json)
    #     response_getFundrateLog_data = response_getFundrateLog.json()
    #     assert response_getFundrateLog_data["code"] == "OK", response_getFundrateLog_data
    #
    # # 获取客户资产分析//查询天数（例如：7,30,90，最多只能查询90天）
    # def BtccApiTest_QT_getAssetAnalysis(self):
    #     getAssetAnalysis_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     getAssetAnalysis_json = {"queryType": 7, "currency": "USDT"}
    #     response_getAssetAnalysis = requests.get(url=WapiUat + "/v2/person/getAssetAnalysis",headers=getAssetAnalysis_Header,json=getAssetAnalysis_json)
    #     response_getAssetAnalysis_data = response_getAssetAnalysis.json()
    #     assert response_getAssetAnalysis_data["code"] == "OK", response_getAssetAnalysis_data
    #
    # # 获取客户月收益//查询月份（例如：2023/09）
    # def BtccApiTest_QT_getProfitOfMonth(self):
    #     getProfitOfMonth_Header = {"token": trade_token, "lang": lang,"callType": "app"}
    #     getProfitOfMonth_json = {"dateFormat": "2023/09", "currency": "USDT"}
    #     response_getProfitOfMonth = requests.get(url=WapiUat + "/v2/person/getProfitOfMonth",headers=getProfitOfMonth_Header,params=getProfitOfMonth_json)
    #     response_getProfitOfMonth_data = response_getProfitOfMonth.json()
    #     assert response_getProfitOfMonth_data["code"] == "OK", response_getProfitOfMonth_data

# # report
# pytest.main(['--report=_report.html',
#              '--title=BtccApiTest',
#              '--desc=基于Pytest的API自动化脚本',
#              '--template=2'])

if __name__ == "__main":
    TestBtcc()