# Phase 4 · Compose and the chat API

[Course index](../README.md)

**Goal** • Run three services with one command. Save a chat message, trace the first read to PostgreSQL and the next read to Redis.

## 09 · Read Compose one service at a time

The Dockerfile builds the Python image. Compose describes which containers to run together. The project network gives each service a hostname matching its YAML key.

Start with this mental translation of the commands you already know.

- `docker build .` becomes `build: .` under api.
- `docker run redis:7-alpine` becomes `image: redis:7-alpine` under redis.
- `-p` becomes ports. Only the API needs a browser connection.
- `-e` becomes environment. Each service gets the values it needs.
- `-v` becomes volumes. The db service mounts the project volume.
- `--network` is optional here. Compose connects the services automatically.

### compose.yaml

In a folder called chat-api, save the files in this phase together. The GitHub version includes these files in labs/chat-api.

```yaml
services:
  api:
    build: .
    ports:
      - "127.0.0.1:${APP_PORT:-8000}:8000"
    environment:
      PGHOST: db
      PGUSER: chat
      PGDATABASE: chat
      PGPASSWORD: ${DB_PASSWORD:?Set DB_PASSWORD in .env}
      REDIS_HOST: redis
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_healthy

  db:
    image: postgres:17
    environment:
      POSTGRES_USER: chat
      POSTGRES_DB: chat
      POSTGRES_PASSWORD: ${DB_PASSWORD:?Set DB_PASSWORD in .env}
    volumes:
      - records:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "chat", "-d", "chat"]
      interval: 3s
      timeout: 3s
      retries: 15

  redis:
    image: redis:7-alpine
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 3s
      timeout: 2s
      retries: 10

volumes:
  records:
```

**Read it from the bottom** • records declares storage. db mounts it. Redis answers PING. The API starts once both readiness checks pass. Startup checks do not guarantee that a dependency stays available.

## 10 · Set configuration without changing code

Create a new local .env once in this fresh lab directory. Keep it when restarting the database. These commands refuse to replace an existing file.

```powershell
if (Test-Path .env) { throw 'Keep the existing .env file' } else {
    @("APP_PORT=8000", "DB_PASSWORD=$([guid]::NewGuid().ToString('N'))") | Set-Content .env -Encoding ascii
}
docker compose config --quiet
```

Compose substitutes values from .env into the YAML. The shell can override those values. The environment block explicitly passes settings into a service. An env_file block can pass a whole file into a container. Python reads the resulting variables with `os.getenv`. In this example psycopg reads the standard PG variables directly.

**Check understanding** • APP_PORT controls the browser port. Change it to 9000 and run `docker compose up -d` after the initial build. Uvicorn still listens on 8000 inside the container. Update the test URL accordingly.

Keep .env out of Git and the image. This lab uses a disposable password. Anyone with access to container configuration may see it. Use managed secrets for real deployments.

## 11 · Build a chat history API

### requirements.txt

```text
fastapi>=0.115,<1
uvicorn>=0.30,<1
psycopg[binary]>=3.2,<4
redis>=5,<7
```

### Dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
USER 10001
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

### app.py

```python
import json
import os
from contextlib import asynccontextmanager

import psycopg
import redis
from fastapi import FastAPI
from pydantic import BaseModel, Field

cache = redis.Redis(host=os.environ["REDIS_HOST"], decode_responses=True,
                    socket_connect_timeout=2, socket_timeout=2)
key = "practice:messages"

@asynccontextmanager
async def lifespan(app):
    with psycopg.connect() as db:
        db.execute("CREATE TABLE IF NOT EXISTS messages (id SERIAL PRIMARY KEY, body TEXT NOT NULL)")
    yield

app = FastAPI(lifespan=lifespan)

class Message(BaseModel):
    text: str = Field(min_length=1, max_length=500)

@app.post("/messages", status_code=201)
def save(message: Message):
    with psycopg.connect() as db:
        db.execute("INSERT INTO messages (body) VALUES (%s)", (message.text,))
    cache.delete(key)
    return {"saved": True}

@app.get("/messages")
def history():
    hit = cache.get(key)
    if hit is not None:
        return {"source": "Redis", "messages": json.loads(hit)}
    with psycopg.connect() as db:
        rows = db.execute("SELECT body FROM messages ORDER BY id").fetchall()
    items = [row[0] for row in rows]
    cache.set(key, json.dumps(items), ex=60)
    return {"source": "PostgreSQL", "messages": items}
```

### Start and verify

```powershell
docker compose up --build -d
docker compose ps -a
docker compose logs --tail=30 api
```

Wait for application startup to complete. Open [Swagger UI](http://127.0.0.1:8000/docs) or run the following in PowerShell.

```powershell
$url = 'http://127.0.0.1:8000/messages'
Invoke-RestMethod -Method Post -Uri $url -ContentType 'application/json' -Body '{"text":"What is Docker?"}'
Invoke-RestMethod $url
Invoke-RestMethod $url
docker compose exec redis redis-cli TTL practice:messages
docker compose exec db psql -U chat -d chat -c "SELECT * FROM messages"
```

**What to observe** • POST commits the row and clears the old cache. The first GET loads PostgreSQL and stores the result for 60 seconds. The second GET reads Redis. After expiry, PostgreSQL answers again. A TTL of -2 means the key is absent.

### Prove persistence

```powershell
docker compose down
docker compose up -d
```

After startup, repeat the GET. The old message should remain because records survives ordinary down. Keep the same project directory and volume. Adding `-v` to down deletes the practice database volume.

**Scope** • This local example has one shared history. Use synthetic messages only. Production work includes separate user histories, authorization, pagination, migrations and recovery from Redis failures. A database write can succeed before cache deletion fails, so verify the row before retrying a failed POST.

**Exercise** • Add a second message within 60 seconds. Predict the next source. PostgreSQL should answer because POST invalidated the previous cache.

[Compose quickstart](https://docs.docker.com/compose/gettingstarted/) · [Startup order](https://docs.docker.com/compose/how-tos/startup-order/)

[Phase 5 · Debugging and Dockerfiles](05-debugging-and-dockerfiles.md)
