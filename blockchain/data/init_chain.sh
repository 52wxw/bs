#!/bin/bash
# FISCO BCOS单节点链初始化脚本
# 依赖：已安装FISCO BCOS客户端

# 创建节点目录
mkdir -p /data/node
cd /data/node

# 生成节点配置
fisco-bcos genesis -g genesis.json -p 30303 -r 8545 -b 2020000000

# 生成节点证书
fisco-bcos cert -o .

# 部署日志存证合约
fisco-bcos deploy --abi /app/contract/LogStore.abi --bin /app/contract/LogStore.bin --url http://localhost:8545

# 启动节点
fisco-bcos node -c config.ini
