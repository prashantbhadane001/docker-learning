# 7.26 · Production FastAPI Dockerfile

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Three working patterns

**Simple script** • Use the first-image Dockerfile from Lesson 04 and supply app.py.

**Prediction with a local trained model** • Supply a compatible dependency list, your own trusted model and a predict.py that reads it.

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY predict.py model.pkl ./
CMD ["python", "predict.py"]
```

**RAG backend** • Each copied folder must exist. Supply Uvicorn and FastAPI in requirements.txt and define app in main.py.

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

**Full saved reading** · [Lesson 13 · Write a Dockerfile from the startup command](../../references/saved-course/lessons/13.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-25-writing-dockerfile-independently/README.md) · [Next lesson](../../phase-08-advanced-docker-optimization/lesson-01-multi-stage-docker-builds/README.md)
