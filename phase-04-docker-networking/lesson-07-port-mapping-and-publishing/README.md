# 4.7 · Port mapping and publishing

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Which port should I use?

- Browser on Windows visiting a published API • `127.0.0.1:8080` for a mapping of `127.0.0.1:8080:8000`.
- API talking to Redis on the same network • `d08-cache:6379`. No host port required.
- Container contacting a laptop service on Docker Desktop • `host.docker.internal` and the service's reachable port.
- Uvicorn inside an API container • listen on `0.0.0.0` so the Docker network can reach it.

A user-defined bridge fits one host. Host networking shares the host stack where supported. None isolates a process from external networking. Overlay networks can span hosts in a configured cluster.

```powershell
docker stop d08-cache
docker rm d08-cache
docker network rm d08-net
```

**Checkpoint** • If PostgreSQL is published as 5433 on your laptop and listens on 5432 inside a service called db, another service uses `db:5432`. A laptop client uses `127.0.0.1:5433`.

[Docker storage](https://docs.docker.com/engine/storage/) · [PostgreSQL image](https://hub.docker.com/_/postgres) · [Bridge networks](https://docs.docker.com/engine/network/drivers/bridge/)

**Full saved reading** · [Lesson 08 · Choose the address from the client's point of view](../../references/saved-course/lessons/08.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-06-docker-dns/README.md) · [Next lesson](../lesson-08-localhost-vs-ip-addresses/README.md)
