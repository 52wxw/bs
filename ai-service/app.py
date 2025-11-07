from flask import Flask, request, jsonify
import json
import os
import time
import redis
from agent.network_agent import NetworkAgent
from blockchain.client import BlockchainClient
from dotenv import load_dotenv

# 修复：补充导入
load_dotenv()
app = Flask(__name__)
redis_client = redis.Redis.from_url(os.getenv("REDIS_URL"))

# 初始化Agent
agent = NetworkAgent(
    ollama_url=os.getenv("OLLAMA_URL"),
    collect_service_url=os.getenv("COLLECT_SERVICE_URL")
)
# 初始化区块链客户端
bc_client = BlockchainClient(os.getenv("BLOCKCHAIN_URL"))

@app.post("/api/ai/analyze")
def analyze():
    data = request.json
    device_id = data.get("device_id")
    if not device_id:
        return jsonify({"code": 400, "msg": "设备ID不能为空"})
    
    # 获取采集数据
    metrics_str = redis_client.get(f"metrics:{device_id}")
    if not metrics_str:
        return jsonify({"code": 404, "msg": "未找到设备采集数据"})
    metrics = json.loads(metrics_str)
    
    # 构建提示词
    prompt = f"""分析设备{device_id}的指标，输出：
    1. 健康评分（0-100）及依据（关键指标阈值对比）；
    2. 异常项（严重等级P0-P3，附日志证据）；
    3. 修复建议（厂商专用命令）；
    4. 推理链路（步骤拆解）。
    指标：{metrics}"""
    
    try:
        # 调用LLM生成报告
        report = agent.llm(prompt)
        
        # 自动修复P3级接口故障
        repair_result = ""
        if "P3" in report and "接口down" in report:
            repair_result = agent.auto_heal(device_id, "接口down")
            report += f"\n自动修复结果：{repair_result}"
        
        # 日志上链（仅存哈希）
        log_data = {
            "device_id": device_id,
            "type": "inspect",
            "time": time.strftime("%Y-%m-%d %H:%M:%S"),
            "report_hash": bc_client._calc_hash(report)  # 修复：仅存哈希
        }
        bc_client.upload_log(log_data, operator="ai-system")
        
        return jsonify({
            "code": 200,
            "report": report,
            "evidence": extract_evidence(report),
            "log_hash": log_data["report_hash"]
        })
    except Exception as e:
        return jsonify({"code": 500, "msg": f"分析失败：{str(e)}"})

def extract_evidence(report):
    """提取关键证据"""
    if not report:
        return []  # 修复：处理空报告
    evidence = []
    for line in report.split("\n"):
        if "依据：" in line or "证据：" in line:
            evidence.append(line.strip())
    return evidence

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8002)
