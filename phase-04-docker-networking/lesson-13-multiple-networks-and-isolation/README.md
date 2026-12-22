# 4.13 · Multiple networks and isolation

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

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

**Full saved reading** · [Lesson 08 · Choose the address from the client's point of view](../../references/saved-course/lessons/08.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-12-fastapi-postgresql-redis-project/README.md) · [Next lesson](../lesson-14-networking-troubleshooting/README.md)
