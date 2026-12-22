# Docker Networking

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/08.md)

```powershell
docker network create d08-net
docker run -d --name d08-cache --network d08-net redis:7-alpine
docker network inspect d08-net
docker run --rm --network d08-net redis:7-alpine redis-cli -h d08-cache ping
```

```powershell
docker stop d08-cache
docker rm d08-cache
docker network rm d08-net
```

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

```powershell
docker build -t network-practice-api:1.0 .
docker network create ai-practice-network
docker run -d --name d08-redis --network ai-practice-network --network-alias redis redis:7-alpine
docker run -d --name d08-api --network ai-practice-network -p 127.0.0.1:8000:8000 -e REDIS_HOST=redis network-practice-api:1.0
docker network inspect ai-practice-network
docker port d08-api
docker logs d08-api
```

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
docker exec d08-api python -c "import socket; print(socket.gethostbyname('redis'))"
docker stop d08-redis
Invoke-RestMethod http://127.0.0.1:8000/health
docker start d08-redis
```

```powershell
docker network disconnect ai-practice-network d08-api
docker inspect d08-api --format '{{json .NetworkSettings.Networks}}'
docker network connect ai-practice-network d08-api
docker exec d08-api python -c "import redis; print(redis.Redis(host='redis').ping())"
```

```powershell
docker stop d08-api d08-redis
docker rm d08-api d08-redis
docker network rm ai-practice-network
```
