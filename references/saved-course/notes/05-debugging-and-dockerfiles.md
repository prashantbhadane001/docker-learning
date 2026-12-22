# Phase 5 · Debugging and Dockerfiles

[Course index](../README.md)

**Goal** • Identify a failing component before changing a Dockerfile or restarting a service. Use the Phase 4 project.

## 12 · Diagnose failures in order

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

### Read exit codes carefully

0 typically means successful completion. 1 often indicates an application exception. 137 commonly follows SIGKILL, while 143 commonly follows SIGTERM. A forced stop can also produce 137. Check memory evidence before assuming a model exceeded its limit.

```powershell
docker stats --no-stream
docker inspect --format '{{.State.OOMKilled}}' $(docker compose ps -aq api)
```

For a stopped service, exec is unavailable. Use logs and inspect. Record the symptom, evidence, cause, fix and successful request.

## 13 · Write a Dockerfile from the startup command

Ask which Python version the app uses, which system tools it needs, which files must be present and how you normally launch it. Follow the order of the Phase 4 Dockerfile.

- **FROM and WORKDIR** choose the base and the directory for later operations.
- **COPY** brings in ordinary files. **ADD** can also extract supported local tar archives. Use COPY when plain copying is enough.
- **RUN** installs dependencies during the build. Starting Uvicorn here would keep the build occupied.
- **CMD** supplies the default startup command. The exec form uses a JSON array and avoids an extra shell.
- **ENTRYPOINT** sets the executable. With an exec-form entrypoint, arguments after the image replace CMD and are passed to that executable.
- **ARG** supplies a build input. **ENV** stores a default environment value for subsequent steps and containers. Keep credentials out of both.
- **USER** selects the account. Grant write access only to required directories.
- **EXPOSE** documents a port. Publish with `-p` or Compose ports.
- **HEALTHCHECK** runs a probe. Unhealthy status alone does not restart a process.

### Experiment with default arguments

In a separate empty folder, save this Dockerfile.

```dockerfile
ARG PYTHON_VERSION=3.11
FROM python:${PYTHON_VERSION}-slim
ENV TOP_K=5
ENTRYPOINT ["python", "-c", "import os,sys; print(sys.argv[1], os.environ['TOP_K'])"]
CMD ["demo-model"]
```

```powershell
docker build --build-arg PYTHON_VERSION=3.12 -t d13-tool .
docker run --rm d13-tool
docker run --rm -e TOP_K=10 d13-tool second-model
docker run --rm --entrypoint python d13-tool --version
```

Expect demo-model 5, then second-model 10, then Python 3.12.x. The input argument and TOP_K changed without rebuilding. The final command replaces the entrypoint itself.

**Independent task** • Write a Dockerfile for main.py with a FastAPI object named app. Install requirements first, use /backend, listen on port 8080, then publish it locally on 9000. Check your answer by opening /docs and explaining which port the browser used.

[Dockerfile reference](https://docs.docker.com/reference/dockerfile/) · [Compose CLI](https://docs.docker.com/reference/cli/docker/compose/)

[Phase 6 · Optimization, security and deployment](06-optimization,-security-and-deployment.md)
