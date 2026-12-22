# 2.6 · Docker run

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Follow a real server

```powershell
docker run -d --name d03-web -p 127.0.0.1:8083:8000 python:3.11-slim python -m http.server 8000 --directory /tmp
docker port d03-web
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8083/
docker logs d03-web
docker top d03-web
```

Wait for the server to start before requesting the page. The browser reaches host port 8083. Docker forwards traffic to port 8000 inside the container. Look for the GET request and status 200 in the logs. The server keeps running after PowerShell returns because `-d` starts it in the background.

**If it fails** • `docker --version` only checks the CLI. Use `docker version` to check the server connection too. If the port is taken, change 8083 on the host side and use that port in the URL.

```powershell
docker stop d03-web
docker rm d03-web
```

**Phase checkpoint** • Explain why closing a terminal leaves the detached server running while a version check finishes immediately.

[Docker Engine](https://docs.docker.com/engine/) · [Run containers](https://docs.docker.com/engine/containers/run/)

**Full saved reading** · [Lesson 03 · Follow a Docker command](../../references/saved-course/lessons/03.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-05-docker-pull/README.md) · [Next lesson](../lesson-07-container-lifecycle/README.md)
