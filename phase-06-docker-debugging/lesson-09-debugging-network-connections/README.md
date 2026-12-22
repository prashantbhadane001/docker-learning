# 6.9 · Debugging network connections

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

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

**Full saved reading** · [Lesson 12 · Diagnose failures in order](../../references/saved-course/lessons/12.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-08-debugging-port-conflicts/README.md) · [Next lesson](../lesson-10-debugging-volume-issues/README.md)
