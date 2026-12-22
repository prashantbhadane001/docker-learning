# Networking Errors

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/08.md)

### Start with the client

A port identifies a listening service. An IP address identifies a network interface. DNS translates a name to an address. Inside the API container, localhost reaches only the API's network namespace. The name redis points to the Redis service on the same user-defined network.

```mermaid
flowchart LR
    A[Windows browser] -->|127.0.0.1 port 8000| B[FastAPI]
    B -->|redis port 6379| C[Redis]
```

The built-in default bridge has limited automatic name discovery. A user-defined bridge supplies DNS for named containers. Publishing one API port lets a browser enter the network. Redis needs no published host port for this example.


On an ordinary bridge network, localhost means the machine or container running the client. A service name gives another container a stable address even if its IP changes.

```powershell
docker network create d08-net
docker run -d --name d08-cache --network d08-net redis:7-alpine
docker network inspect d08-net
docker run --rm --network d08-net redis:7-alpine redis-cli -h d08-cache ping
```

Expect PONG once Redis is ready. The second container runs only a client. Docker DNS translates d08-cache into the server's address.

**Break it deliberately** • Replace d08-cache with localhost in the last command. The client looks inside its own container and normally gets connection refused. Restore the server name.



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



### Build and start by hand

```powershell
docker build -t network-practice-api:1.0 .
docker network create ai-practice-network
docker run -d --name d08-redis --network ai-practice-network --network-alias redis redis:7-alpine
docker run -d --name d08-api --network ai-practice-network -p 127.0.0.1:8000:8000 -e REDIS_HOST=redis network-practice-api:1.0
docker network inspect ai-practice-network
docker port d08-api
docker logs d08-api
```

After Uvicorn starts, run the following.

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
docker exec d08-api python -c "import socket; print(socket.gethostbyname('redis'))"
docker stop d08-redis
Invoke-RestMethod http://127.0.0.1:8000/health
docker start d08-redis
```

Expect both services to say ok at first. The second request deliberately produces HTTP 503, which PowerShell reports as an error. The root URL still works. Retry health after Redis is ready.



### Diagnose a broken network

```powershell
docker network disconnect ai-practice-network d08-api
docker inspect d08-api --format '{{json .NetworkSettings.Networks}}'
docker network connect ai-practice-network d08-api
docker exec d08-api python -c "import redis; print(redis.Redis(host='redis').ping())"
```

The final command should print True. If the browser still fails, inspect the port mapping separately. A DNS failure points to network membership or a misspelled name. A refused connection points to the listening process or port.

```powershell
docker stop d08-api d08-redis
docker rm d08-api d08-redis
docker network rm ai-practice-network
```

**Exercise** • Publish the API on 8090. Keep Uvicorn on 8000 and Redis on 6379. Which value changes in Python? None. Only the host side of the port mapping changes.
