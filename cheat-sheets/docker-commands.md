# Docker Commands

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/06.md)

```powershell
docker create --name lesson-server -p 127.0.0.1:8080:8000 python:3.11-slim python -m http.server 8000 --directory /tmp
docker ps -a --filter "name=lesson-server"
docker start lesson-server
docker run -d --name quick-server -p 127.0.0.1:8081:8000 python:3.11-slim python -m http.server 8000 --directory /tmp
docker port lesson-server
docker exec -it lesson-server sh
```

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

```powershell
docker stop d06-worker
docker cp d06-worker:/tmp/result ./result.txt
docker rm d06-worker d04-first
```

```powershell
docker run --name d06-fail python:3.11-slim python -c "raise RuntimeError('missing model')"
docker logs d06-fail
docker inspect --format '{{json .State}}' d06-fail
docker rm d06-fail
```
