# 5.13 · Depends on

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Add a readiness check

Replace the entire two-service file with the following version. The repository copy already contains this version.

```yaml
services:
  api:
    build: .
    ports:
      - "127.0.0.1:8000:8000"
    environment:
      REDIS_HOST: redis
      REDIS_PORT: "6379"
    depends_on:
      redis:
        condition: service_healthy
  redis:
    image: redis:7-alpine
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 5
      start_period: 5s
```

```powershell
docker compose up -d
docker compose exec api printenv REDIS_HOST
docker compose exec redis redis-cli ping
docker network ls
docker compose logs -f api
```

Expect redis and PONG. End log following with Ctrl+C. The default network is usually named after the folder with _default appended. Use `docker network inspect` with the name you actually see.

| Need | Command |
|---|---|
| Start in foreground and see logs | docker compose up |
| Start detached | docker compose up -d |
| Rebuild copied source | docker compose up --build -d |
| Enter the API | docker compose exec api sh |
| Stop but keep containers | docker compose stop |
| Start those containers | docker compose start |
| Restart one existing process | docker compose restart api |
| Remove containers and project network | docker compose down |

Stop the two-service lab with `docker compose down` before moving to the next folder.

**Full saved reading** · [Lesson 09 · Read Compose one service at a time](../../references/saved-course/lessons/09.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-12-env-file-and-variable-interpolation/README.md) · [Next lesson](../lesson-14-compose-commands/README.md)
