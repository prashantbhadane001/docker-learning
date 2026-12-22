# Dockerfile Instructions

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/13.md)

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

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY predict.py .
ENTRYPOINT ["python", "predict.py"]
CMD ["gemma"]
```

```powershell
docker build -t model-demo .
docker run --rm model-demo
docker run --rm model-demo llama
docker run --rm model-demo mistral
docker run --rm --entrypoint python model-demo --version
```

```dockerfile
CMD python app.py
```

```dockerfile
CMD ["python", "app.py"]
```

```dockerfile
COPY src/ ./src/
COPY model.pkl /models/
ADD dataset.tar.gz /data/
```

```dockerfile
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
```

```dockerfile
RUN useradd --create-home appuser
USER appuser
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --retries=3 CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health',timeout=3)"
```

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY predict.py model.pkl ./
CMD ["python", "predict.py"]
```

```dockerfile
FROM python:3.11-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .
COPY agents/ ./agents/
COPY services/ ./services/
COPY prompts/ ./prompts/
COPY utils/ ./utils/
USER 10001
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```dockerfile
FROM python:3.12-slim
WORKDIR /backend
ENV TOP_K=10
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .
COPY services/ ./services/
COPY utils/ ./utils/
COPY prompts/ ./prompts/
EXPOSE 8080
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
```

```powershell
docker build -t document-processor:v1 .
docker run -d --name d13-doc -p 127.0.0.1:9000:8080 -e TOP_K=20 document-processor:v1
docker exec d13-doc printenv TOP_K
docker logs d13-doc
docker stop d13-doc
docker rm d13-doc
```
