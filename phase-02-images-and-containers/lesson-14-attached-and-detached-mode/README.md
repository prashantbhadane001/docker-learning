# 2.14 · Attached and detached mode

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Web server lifecycle lab

```powershell
docker create --name lesson-server -p 127.0.0.1:8080:8000 python:3.11-slim python -m http.server 8000 --directory /tmp
docker ps -a --filter "name=lesson-server"
docker start lesson-server
docker run -d --name quick-server -p 127.0.0.1:8081:8000 python:3.11-slim python -m http.server 8000 --directory /tmp
docker port lesson-server
docker exec -it lesson-server sh
```

In the shell, run `pwd` and `exit`. Open both browser ports. The first server remains available because only your extra shell exited. Use `docker logs -f lesson-server` to watch requests. Ctrl+C ends log following. Attaching to the main process instead can forward an interrupt to the application.

```powershell
docker pause lesson-server
docker ps
docker unpause lesson-server
docker stop --timeout 5 lesson-server
docker inspect --format '{{.State.ExitCode}}' lesson-server
docker start lesson-server
docker restart lesson-server
docker stop lesson-server quick-server
docker rm lesson-server quick-server
```

During pause, requests can stall because processes are frozen. Stop sends the configured stop signal and waits for shutdown. After the timeout Docker can force termination. Use `docker kill` only when you intend immediate termination.


```powershell
docker create --name d06-worker python:3.11-slim python -u -c "import time; print('ready'); time.sleep(600)"
docker start d06-worker
docker logs d06-worker
docker exec d06-worker sh -c 'echo saved > /tmp/result'
docker pause d06-worker
docker unpause d06-worker
docker restart d06-worker
docker exec d06-worker cat /tmp/result
docker stats --no-stream d06-worker
```

**Observe** • The file still says saved. Restarting starts a fresh process in the same container. Pausing freezes the existing process. Removing the container discards its writable layer.

- `run` creates and starts. `start` reuses an existing container.
- `exec` launches a second process. `attach` connects to the main process streams, so an interrupt may affect the application.
- `stop` requests shutdown and waits before forcing it. `kill` sends SIGKILL by default. A worker writing results needs a chance to finish.
- `logs -f` follows output. Ctrl+C stops following.

```powershell
docker stop d06-worker
docker cp d06-worker:/tmp/result ./result.txt
docker rm d06-worker d04-first
```

**Checkpoint** • Read result.txt locally. Which copy survives removal? Only the exported file. Next, give the container a storage location that survives automatically.

[Build cache](https://docs.docker.com/build/cache/optimize/) · [Container commands](https://docs.docker.com/reference/cli/docker/container/)

**Full saved reading** · [Lesson 06 · Manage a container through its lifecycle](../../references/saved-course/lessons/06.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-13-docker-rm-and-rmi/README.md) · [Next lesson](../lesson-15-interactive-containers/README.md)
