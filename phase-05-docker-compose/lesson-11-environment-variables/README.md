# 5.11 · Environment variables

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Build a standalone configuration lab

Use a new directory, labs/env-api in the repository. No Redis or database is needed.

**.env**

```text
APP_NAME=AI Assistant
MODEL_NAME=llama
TOP_K=5
APP_PORT=8000
```

**app.py**

```python
import os
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "application": os.getenv("APP_NAME"),
        "model": os.getenv("MODEL_NAME"),
        "top_k": int(os.getenv("TOP_K", "5"))
    }
```

**requirements.txt**

```text
fastapi
uvicorn
```

**Dockerfile**

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

**compose.yaml**

```yaml
services:
  api:
    build: .
    ports:
      - "127.0.0.1:${APP_PORT}:8000"
    environment:
      APP_NAME: ${APP_NAME}
      MODEL_NAME: ${MODEL_NAME}
      TOP_K: ${TOP_K}
```

If using the repository, copy the provided sample to .env on first use with `Copy-Item .env.example .env`. In the new directory, run the following commands.

```powershell
docker compose config
docker compose up --build -d
docker compose exec api printenv MODEL_NAME
Invoke-RestMethod http://127.0.0.1:8000/
```

Wait for startup. Expect AI Assistant, llama and 5. Python receives strings. The int conversion gives top_k its numeric type. A missing value uses the fallback, while an invalid string such as five raises an error.

**Full saved reading** · [Lesson 10 · Set configuration without changing code](../../references/saved-course/lessons/10.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-10-networks/README.md) · [Next lesson](../lesson-12-env-file-and-variable-interpolation/README.md)
