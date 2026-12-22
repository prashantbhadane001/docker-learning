# 10.12 · FastAPI PostgreSQL Redis project

> Outline plus related reading. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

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

**Full saved reading** · [Lesson 11 · Build a chat history API](../../references/saved-course/lessons/11.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-11-development-vs-production/README.md) · [Next lesson](../../phase-11-docker-for-ai-ml-genai/lesson-01-why-docker-for-ai-ml/README.md)
