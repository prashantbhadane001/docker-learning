# Docker Debugging

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/12.md)

```powershell
docker version
docker compose config --quiet
docker compose ps -a
docker compose logs --tail=60 api
docker compose logs --tail=30 db redis
```

```powershell
docker compose stop redis
Invoke-RestMethod http://127.0.0.1:8000/messages
docker compose logs --tail=35 api
docker compose start redis
docker compose exec redis redis-cli ping
docker compose exec api python -c "import socket; print(socket.gethostbyname('redis'))"
docker compose exec api python -c "import redis; print(redis.Redis(host='redis').ping())"
Invoke-RestMethod http://127.0.0.1:8000/messages
```

```powershell
docker stats --no-stream
docker inspect --format '{{.State.OOMKilled}}' $(docker compose ps -aq api)
```

```powershell
docker --version
docker version
docker context ls
wsl --status
```

```powershell
docker compose ps -a
docker compose logs --tail=50 api
docker compose run --rm --no-deps api printenv PGHOST
```

```powershell
docker ps --format 'table {{.Names}}\t{{.Ports}}'
Get-NetTCPConnection -LocalPort 8000 -State Listen | ForEach-Object { Get-Process -Id $_.OwningProcess }
```

```powershell
docker compose exec api cat /app/app.py
docker compose up --build -d api
```

```powershell
docker compose exec api printenv REDIS_HOST
docker compose exec api python -c "import os; print(bool(os.getenv('PGPASSWORD')))"
```

```powershell
docker compose port api 8000
docker compose exec api python -c "import urllib.request; print(urllib.request.urlopen('http://127.0.0.1:8000/openapi.json').status)"
```

```powershell
docker compose logs --tail=100 qdrant
docker compose exec api python -c "import socket; print(socket.gethostbyname('qdrant'))"
docker compose exec api python -c "import socket; s=socket.create_connection(('qdrant',6333),timeout=3); print('Connected'); s.close()"
```
