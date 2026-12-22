# 6.16 · Real world debugging practical

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Extend the method to a vector database

If the API logs identify qdrant:6333, check the Qdrant service logs, DNS, then TCP from the API container. This requires the optional Qdrant service.

```powershell
docker compose logs --tail=100 qdrant
docker compose exec api python -c "import socket; print(socket.gethostbyname('qdrant'))"
docker compose exec api python -c "import socket; s=socket.create_connection(('qdrant',6333),timeout=3); print('Connected'); s.close()"
```

A successful TCP connection still leaves authentication, collection names, vector dimensions and query logic to verify. Repeat the original request after the repair.

**Practice record** • For each failure record symptom, first command, useful evidence, fix and repeat request. A useful incident note says exactly which service failed and what proved recovery.

**Full saved reading** · [Lesson 12 · Diagnose failures in order](../../references/saved-course/lessons/12.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-15-cpu-and-memory-debugging/README.md) · [Next lesson](../../phase-07-dockerfile-in-depth/lesson-01-dockerfile-fundamentals/README.md)
