from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
from protocols.ssh_client import SSHClient
from protocols.snmp_client import SNMPClient
import redis
import os

app = FastAPI()
redis_client = redis.Redis.from_url(os.getenv("REDIS_URL"))

# 加载厂商命令集（插件化）
def load_cmd_profile(vendor, model):
    with open(f"cmd_profiles/{vendor.lower()}_{model.lower()}.json", "r") as f:
        return json.load(f)["cmds"]

class CollectRequest(BaseModel):
    device_id: int
    ip: str
    vendor: str
    model: str
    protocol: str
    username: str
    password: str

@app.post("/api/collect")
def collect_data(req: CollectRequest):
    # 加载对应厂商命令集
    try:
        cmds = load_cmd_profile(req.vendor, req.model)
    except FileNotFoundError:
        raise HTTPException(status_code=400, detail="未找到设备命令集")
    
    # 按协议采集数据
    if req.protocol == "ssh":
        client = SSHClient(req.ip, req.username, req.password)
        metrics = client.execute_cmds(cmds)
    elif req.protocol == "snmp":
        client = SNMPClient(req.ip, req.password)  # password为SNMP community
        metrics = client.get_metrics(["cpu", "memory", "interface"])
    else:
        raise HTTPException(status_code=400, detail="不支持的协议")
    
    # 缓存采集结果（供AI服务）
    redis_client.set(f"metrics:{req.device_id}", json.dumps(metrics), ex=3600)
    return {"code": 200, "data": metrics}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8001)
