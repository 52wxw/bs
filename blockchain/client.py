import requests
import json
import hashlib
from web3 import Web3

class BlockchainClient:
    def __init__(self, chain_url):
        self.web3 = Web3(Web3.HTTPProvider(chain_url))
        self.contract_address = "0xYourDeployedContractAddress"  # 合约部署后的地址
        # 合约ABI（简化版）
        self.contract_abi = [
            {
                "inputs": [
                    {"name": "deviceId", "type": "string"},
                    {"name": "opType", "type": "string"},
                    {"name": "logHash", "type": "string"},
                    {"name": "operator", "type": "string"}
                ],
                "name": "uploadLog",
                "outputs": [],
                "type": "function"
            },
            {
                "inputs": [{"name": "logId", "type": "uint256"}],
                "name": "getLog",
                "outputs": [
                    {"name": "deviceId", "type": "string"},
                    {"name": "opType", "type": "string"},
                    {"name": "logHash", "type": "string"},
                    {"name": "timestamp", "type": "uint256"},
                    {"name": "operator", "type": "string"}
                ],
                "type": "function"
            }
        ]
        self.contract = self.web3.eth.contract(address=self.contract_address, abi=self.contract_abi)

    def _calc_hash(self, content):
        """计算内容的SHA256哈希"""
        return hashlib.sha256(json.dumps(content).encode()).hexdigest()

    def upload_log(self, log_data, operator="system"):
        """上传日志到区块链"""
        log_hash = self._calc_hash(log_data)
        # 调用合约上传（使用默认账户）
        tx_hash = self.contract.functions.uploadLog(
            deviceId=str(log_data["device_id"]),
            opType=log_data["type"],
            logHash=log_hash,
            operator=operator
        ).transact({"from": self.web3.eth.accounts[0]})
        # 等待交易确认
        self.web3.eth.wait_for_transaction_receipt(tx_hash)
        return log_hash

    def query_log(self, log_id):
        """查询区块链日志"""
        return self.contract.functions.getLog(log_id).call()
