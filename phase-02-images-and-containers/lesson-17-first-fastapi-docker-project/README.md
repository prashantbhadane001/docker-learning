# 2.17 · First FastAPI Docker project

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Full project · FastAPI calls Redis

Use an empty network-api folder. These same files are in labs/network-api. Start with the code and Dockerfile. Lesson 09 will replace the manual startup commands with Compose.

**requirements.txt**

```text
fastapi
uvicorn
redis
```

**app.py**

```python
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
```

**Dockerfile**

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Full saved reading** · [Lesson 08 · Choose the address from the client's point of view](../../references/saved-course/lessons/08.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-16-first-python-docker-project/README.md) · [Next lesson](../lesson-18-practical-and-common-errors/README.md)
