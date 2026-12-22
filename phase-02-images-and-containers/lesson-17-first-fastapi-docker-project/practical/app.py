import os
import redis
from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()
host = os.getenv("REDIS_HOST", "redis")
port = int(os.getenv("REDIS_PORT", "6379"))
client = redis.Redis(host=host, port=port, socket_connect_timeout=2,
                     socket_timeout=2, decode_responses=True)

@app.get("/")
def home():
    return {"message": "FastAPI is running", "redis_host": host, "redis_port": port}

@app.get("/health")
def health():
    try:
        client.ping()
        return {"api": "ok", "redis": "ok"}
    except redis.RedisError:
        return JSONResponse(status_code=503, content={"api": "ok", "redis": "unavailable"})
