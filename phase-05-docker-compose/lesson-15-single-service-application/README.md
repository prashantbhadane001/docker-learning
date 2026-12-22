# 5.15 · Single service application

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Start with the smallest working file

```yaml
services:
  api:
    build: .
    ports:
      - "127.0.0.1:8000:8000"
    environment:
      REDIS_HOST: redis
  redis:
    image: redis:7-alpine
```

Read indentation as ownership. The api and redis keys line up, so they describe two separate services. The ports list is indented under api. It publishes one API port. Redis uses an existing image. The service name redis becomes its hostname.

```powershell
docker compose version
docker compose config --quiet
docker compose up --build -d
docker compose ps -a
docker compose logs --tail=30 api
Invoke-RestMethod http://127.0.0.1:8000/health
```

Wait for both programs before the request. If the API starts first you may briefly see 503. This explains why readiness matters.

**Full saved reading** · [Lesson 09 · Read Compose one service at a time](../../references/saved-course/lessons/09.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-14-compose-commands/README.md) · [Next lesson](../lesson-16-multiple-service-application/README.md)
