# 1.7 · Docker engine and daemon

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Client, server and API

When you enter `docker ps`, the CLI asks the daemon for container data and formats its answer. A running application can continue when the CLI exits. Docker Desktop bundles a development environment and dashboard. A Linux server can run the engine as a background service.

| CLI action | Simplified Engine API operation |
|---|---|
| docker ps | GET /containers/json |
| docker ps -a | GET /containers/json?all=1 |
| docker images | GET /images/json |
| docker create | POST /containers/create |
| docker start | POST /containers/{id}/start |
| docker stop | POST /containers/{id}/stop |
| docker logs | GET /containers/{id}/logs |
| docker rm | DELETE /containers/{id} |
| docker info | GET /info |

Actual requests include version prefixes and parameters. Linux commonly uses a Unix socket and Windows can use a named pipe. A context selects the endpoint, which may be remote. Access to the daemon is powerful. Keep its socket out of untrusted containers.

The Python Docker SDK can make the same kinds of requests. With the docker Python package installed on a trusted developer machine, this lists running containers.

```python
import docker
client = docker.from_env()
for container in client.containers.list():
    print(container.name, container.status)
```

**Full saved reading** · [Lesson 03 · Follow a Docker command](../../references/saved-course/lessons/03.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-06-docker-architecture/README.md) · [Next lesson](../lesson-08-docker-desktop-installation/README.md)
