# Docker Optimization

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/14.md)

```powershell
docker build -t d14:baseline .
docker history d14:baseline
docker system df -v
```

```dockerfile
FROM python:3.11-slim AS builder
RUN apt-get update && apt-get install -y --no-install-recommends build-essential
RUN python -m venv /opt/venv
COPY requirements.txt /tmp/requirements.txt
RUN /opt/venv/bin/pip install --no-cache-dir -r /tmp/requirements.txt

FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
COPY app.py .
USER 10001
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

```powershell
docker build --target builder -f Dockerfile.multi -t d14:builder .
docker build -f Dockerfile.multi -t d14:runtime .
docker image ls d14
docker run --rm d14:runtime python -c "import psycopg, redis, fastapi, shutil; print(shutil.which('gcc'))"
```

```powershell
Measure-Command { docker build -f Dockerfile.multi -t d14:runtime . }
docker image inspect d14:baseline d14:runtime --format '{{.Size}}'
docker history d14:runtime
```
