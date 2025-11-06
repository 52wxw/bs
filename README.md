# 华为设备AI智能巡检系统（毕业设计）

## 项目简介
基于微服务架构的企业级网络运维平台，支持多厂商设备巡检、AI自主修复、3D拓扑可视化、区块链日志存证，适配毕业设计学术要求与工程实践。

## 技术栈
- 后端：Spring Boot（设备管理）、FastAPI（采集服务）、Flask（AI服务）
- 前端：Vue3 + Element Plus + Three.js（3D拓扑）
- 中间件：MySQL、Redis、FISCO BCOS（区块链）
- AI模型：DeepSeek-R1-7B（微调）、Llama 3 8B、Qwen 7B
- 部署：Docker Compose（演示）、K8s（学术架构）

## 快速部署（Docker Compose）
### 1. 环境准备
- 操作系统：Ubuntu 22.04 / CentOS 9
- Docker + Docker Compose：版本≥20.10
- 内存：≥8GB（AI模型推理需4GB+）

### 2. 部署步骤
1. 克隆项目代码
   ```bash
   git clone https://github.com/your-username/Huawei-AI-Inspection.git
   cd Huawei-AI-Inspection
# bs
