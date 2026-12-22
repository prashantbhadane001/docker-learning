# 8.4 · BuildKit and cache mounts

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Separate the package cache from the build cache

```dockerfile
# syntax=docker/dockerfile:1
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN --mount=type=cache,target=/root/.cache/pip pip install -r requirements.txt
COPY app.py .
CMD ["python", "app.py"]
```

A Docker cache hit skips pip entirely. A BuildKit cache mount lets pip reuse downloads when installation must run again. Keep pip caching enabled when using this mount.

**Full saved reading** · [Lesson 05 · Layers, build cache and versioning](../../references/saved-course/lessons/05.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-03-advanced-layer-caching/README.md) · [Next lesson](../lesson-05-base-image-selection/README.md)
