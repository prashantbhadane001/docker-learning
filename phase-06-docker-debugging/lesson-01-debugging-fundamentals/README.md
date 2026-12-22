# 6.1 · Debugging fundamentals

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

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

**Full saved reading** · [Lesson 12 · Diagnose failures in order](../../references/saved-course/lessons/12.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../../phase-05-docker-compose/lesson-20-practical-and-common-errors/README.md) · [Next lesson](../lesson-02-container-not-starting/README.md)
