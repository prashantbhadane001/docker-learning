# 4.14 · Networking troubleshooting

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Diagnose a broken network

```powershell
docker network disconnect ai-practice-network d08-api
docker inspect d08-api --format '{{json .NetworkSettings.Networks}}'
docker network connect ai-practice-network d08-api
docker exec d08-api python -c "import redis; print(redis.Redis(host='redis').ping())"
```

The final command should print True. If the browser still fails, inspect the port mapping separately. A DNS failure points to network membership or a misspelled name. A refused connection points to the listening process or port.

```powershell
docker stop d08-api d08-redis
docker rm d08-api d08-redis
docker network rm ai-practice-network
```

**Exercise** • Publish the API on 8090. Keep Uvicorn on 8000 and Redis on 6379. Which value changes in Python? None. Only the host side of the port mapping changes.

**Full saved reading** · [Lesson 08 · Choose the address from the client's point of view](../../references/saved-course/lessons/08.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-13-multiple-networks-and-isolation/README.md) · [Next lesson](../../phase-05-docker-compose/lesson-01-what-is-docker-compose/README.md)
