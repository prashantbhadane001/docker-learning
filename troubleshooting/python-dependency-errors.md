# Python Dependency Errors

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/12.md)

# Lesson 12 · Diagnose failures in order



### The first five minutes of a backend incident

Suppose the chatbot returns HTTP 500. The browser has proved the API can receive a request. It has not proved that Redis, PostgreSQL or a vector database works. Record the method, URL, time and error. Reproduce it with synthetic input.

```mermaid
flowchart TD
    A[Request failed] --> B{Engine reachable?}
    B -->|No| C[Check context and Desktop]
    B -->|Yes| D{API running?}
    D -->|No| E[Inspect exit status and traceback]
    D -->|Yes| F{HTTP response received?}
    F -->|No| G[Check port and bind address]
    F -->|Yes| H[Trace failing dependency]
```


Start in the chat-api directory. Save the exact error and the request that caused it. Change one thing and replay that request.

```powershell
docker version
docker compose config --quiet
docker compose ps -a
docker compose logs --tail=60 api
docker compose logs --tail=30 db redis
```

**Interpret the evidence**

- Missing Server section • Check Docker Desktop and `docker context show`.
- YAML error • Check indentation and missing .env values. A valid file can still contain a wrong hostname.
- API exited • Read the last traceback. A missing module belongs in requirements.txt. Rebuild with `docker compose up --build -d api`.
- Name lookup failed • Check the service name and shared network.
- Connection refused • Check that the service is listening on the internal port and ready.
- Authentication failed • Check which user and database the API selected. PostgreSQL initialization variables apply to an empty data directory. Restore matching credentials or rotate the database password deliberately. Preserve the volume.
- Browser unreachable • Run `docker compose port api 8000`. Compare the host port to the URL. Check that Uvicorn listens on 0.0.0.0.
- Old code • Compare `docker compose exec api cat app.py` with your local file. Rebuild files copied by the Dockerfile. For environment changes run `docker compose up -d`.



### Break and repair Redis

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

The first GET should fail in this lab. PONG checks Redis locally. The DNS lookup checks name resolution from the API. True checks the client connection. The final GET verifies the full path. Use your current port if you changed it.



### Read exit codes carefully

0 typically means successful completion. 1 often indicates an application exception. 137 commonly follows SIGKILL, while 143 commonly follows SIGTERM. A forced stop can also produce 137. Check memory evidence before assuming a model exceeded its limit.

```powershell
docker stats --no-stream
docker inspect --format '{{.State.OOMKilled}}' $(docker compose ps -aq api)
```

For a stopped service, exec is unavailable. Use logs and inspect. Record the symptom, evidence, cause, fix and successful request.




### Nine failure drills with fixes

Use only the disposable chat-api project. Restore each change before moving on. Its Python client uses PGHOST. Earlier examples called the equivalent setting DB_HOST.

**1. CLI works but the engine fails**

```powershell
docker --version
docker version
docker context ls
wsl --status
```

The CLI binary can print its own version without a server. A failing Server section suggests the engine, endpoint or context. Confirm the intended local engine before starting containers.

**2. ModuleNotFoundError for redis**

In a scratch copy remove the redis requirement and rebuild. Inspect the traceback. The Redis server runs in its own container. Python also needs the client library in the API image. Restore the requirement and run `docker compose up --build -d api`. When the process has exited use logs, since exec cannot start inside a stopped container.

**3. PostgreSQL connection refused**

Change PGHOST in compose.yaml from db to localhost. Apply the change with up -d. This version opens PostgreSQL during startup, so the API can exit before any requests arrive. Verify the effective value with a temporary command that bypasses application startup.

```powershell
docker compose ps -a
docker compose logs --tail=50 api
docker compose run --rm --no-deps api printenv PGHOST
```

Restore db and run `docker compose up -d`. Confirm GET /messages works.

**4. Host port already allocated**

```powershell
docker ps --format 'table {{.Names}}\t{{.Ports}}'
Get-NetTCPConnection -LocalPort 8000 -State Listen | ForEach-Object { Get-Process -Id $_.OwningProcess }
```

Change APP_PORT to 9000 in .env if needed. Apply with up -d and visit port 9000. The inside port stays 8000. Avoid terminating an unrelated project.

**5. Old code after restart**

```powershell
docker compose exec api cat /app/app.py
docker compose up --build -d api
```

Check the file before and after. If the new image has correct files but the service sees old ones, inspect mount targets. A bind mount can hide the image copy.

**6. Python reads None**

```powershell
docker compose exec api printenv REDIS_HOST
docker compose exec api python -c "import os; print(bool(os.getenv('PGPASSWORD')))"
```

An entry in .env for substitution is only passed through to the service if configured. Check environment or env_file and run up -d. Avoid printing credentials.

**7. Password authentication failed**

A database volume may contain a password set during its first initialization. Restore the matching configuration. For authorized password rotation in this lab, open `docker compose exec db psql -U chat -d chat` and run `\password chat` at its prompt. Update DB_PASSWORD in .env to match and recreate affected services. Never delete the database to correct a password.

**8. Running API, unreachable browser**

```powershell
docker compose port api 8000
docker compose exec api python -c "import urllib.request; print(urllib.request.urlopen('http://127.0.0.1:8000/openapi.json').status)"
```

If the internal request succeeds but the laptop fails, compare the published port and Uvicorn bind address. The chat app exposes /docs, /openapi.json and /messages. A 404 at / can be perfectly normal.

**9. Embedding process exits under load**

Check OOMKilled above and read the host logs. Track memory while the model loads and during a large batch. Reduce batch size and worker count one at a time. Recheck latency and memory. Multiple workers can each hold model weights. A manual SIGKILL can also produce 137.



### Extend the method to a vector database

If the API logs identify qdrant:6333, check the Qdrant service logs, DNS, then TCP from the API container. This requires the optional Qdrant service.

```powershell
docker compose logs --tail=100 qdrant
docker compose exec api python -c "import socket; print(socket.gethostbyname('qdrant'))"
docker compose exec api python -c "import socket; s=socket.create_connection(('qdrant',6333),timeout=3); print('Connected'); s.close()"
```

A successful TCP connection still leaves authentication, collection names, vector dimensions and query logic to verify. Repeat the original request after the repair.

**Practice record** • For each failure record symptom, first command, useful evidence, fix and repeat request. A useful incident note says exactly which service failed and what proved recovery.
