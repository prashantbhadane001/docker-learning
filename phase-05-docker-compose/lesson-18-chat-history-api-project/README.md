# 5.18 · Chat history API project

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Prove persistence

```powershell
docker compose down
docker compose up -d
```

After startup, repeat the GET. The old message should remain because records survives ordinary down. Keep the same project directory and volume. Adding `-v` to down deletes the practice database volume.

**Scope** • This local example has one shared history. Use synthetic messages only. Production work includes separate user histories, authorization, pagination, migrations and recovery from Redis failures. A database write can succeed before cache deletion fails, so verify the row before retrying a failed POST.

**Exercise** • Add a second message within 60 seconds. Predict the next source. PostgreSQL should answer because POST invalidated the previous cache.

[Compose quickstart](https://docs.docker.com/compose/gettingstarted/) · [Startup order](https://docs.docker.com/compose/how-tos/startup-order/)

**Full saved reading** · [Lesson 11 · Build a chat history API](../../references/saved-course/lessons/11.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-17-fastapi-postgresql-redis/README.md) · [Next lesson](../lesson-19-compose-simplified-explanation/README.md)
