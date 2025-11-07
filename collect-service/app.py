from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os
from protocols.ssh_client import SSHClient
from protocols.snmp_client import SNMPClient
import redis
from dotenv import load_dotenv

# 修复：补充导入
load_dotenv()
app = FastAPI()
redis_client = redis.Redis.from_url(os.getenv("REDIS_URL"))

# 加载厂商命令集（插件化）
def load_cmd_profile(vendor, model):
    try:
        with open(f"cmd_profiles/{vendor.lower()}_{model.lower()}.json", "r") as f:
            return json.load(f)["cmds"]
    except FileNotFoundError:
        raise HTTPException(status_code=400, detail=f"未找到{vendor}_{model}的命令集")
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="命令集配置文件格式错误")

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
    try:
        if req.protocol == "ssh":
            client = SSHClient(req.ip, req.username, req.password)
            cmds = load_cmd_profile(req.vendor, req.model)
            metrics = client.execute_cmds(cmds)
        elif req.protocol == "snmp":
            client = SNMPClient(req.ip, req.password, port=161)  # 修复：补充端口
            metrics = client.get_metrics(["cpu", "memory", "interface"])
        else:
            raise HTTPException(status_code=400, detail="不支持的协议（仅支持ssh/snmp）")
        
        # 缓存结果
        redis_client.set(f"metrics:{req.device_id}", json.dumps(metrics), ex=3600)
        return {"code": 200, "data": metrics}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"采集失败：{str(e)}")

# 新增：执行单条命令接口（供AI修复调用）
@app.post("/api/execute")
def execute_command(device_id: int, cmd: str, ip: str, username: str, password: str):
    try:
        client = SSHClient(ip, username, password)
        result = client.execute_single_cmd(cmd)
        return {"code": 200, "data": result}
    except Exception as e:
        return {"code": 500, "msg": f"命令执行失败：{str(e)}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8001)
