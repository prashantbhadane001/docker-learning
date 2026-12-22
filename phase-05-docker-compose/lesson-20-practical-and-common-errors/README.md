# 5.20 · Practical and common errors

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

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

**Full saved reading** · [Lesson 12 · Diagnose failures in order](../../references/saved-course/lessons/12.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-19-compose-simplified-explanation/README.md) · [Next lesson](../../phase-06-docker-debugging/lesson-01-debugging-fundamentals/README.md)
