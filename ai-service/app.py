from flask import Flask, request, jsonify
import json
import redis
from agent.network_agent import NetworkAgent
from blockchain.client import BlockchainClient

app = Flask(__name__)
redis_client = redis.Redis.from_url(os.getenv("REDIS_URL"))
agent = NetworkAgent(
    ollama_url=os.getenv("OLLAMA_URL"),
    collect_service_url=os.getenv("COLLECT_SERVICE_URL")
)
bc_client = BlockchainClient(os.getenv("BLOCKCHAIN_URL"))

@app.post("/api/ai/analyze")
def analyze():
    data = request.json
    device_id = data["device_id"]
    # 获取采集数据
    metrics = json.loads(redis_client.get(f"metrics:{device_id}").decode())
    # 构建带可解释性要求的提示词
    prompt = f"""分析设备{device_id}的指标，输出：
    1. 健康评分（0-100）及依据（关键指标阈值对比）；
    2. 异常项（严重等级P0-P3，附日志证据）；
    3. 修复建议（厂商专用命令）；
    4. 推理链路（步骤拆解）。
    指标：{metrics}"""
    # 调用微调模型
    report = agent.llm(prompt)
    # 若为P3级故障，触发自动修复
    if "P3" in report and "接口down" in report:
        repair_result = agent.auto_heal(device_id, "接口down")
        report += f"\n自动修复结果：{repair_result}"
    # 日志上链
    bc_client.upload_log({
        "device_id": device_id,
        "type": "inspect",
        "content": report,
        "time": time.strftime("%Y-%m-%d %H:%M:%S")
    })
    return jsonify({"code": 200, "report": report, "evidence": extract_evidence(report)})

def extract_evidence(report):
    """从报告中提取关键证据（支持可解释性展示）"""
    evidence = []
    for line in report.split("\n"):
        if "依据：" in line or "证据：" in line:
            evidence.append(line.strip())
    return evidence

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8002)
