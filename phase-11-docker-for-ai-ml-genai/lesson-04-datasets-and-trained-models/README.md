# 11.4 · Datasets and trained models

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

A bind mount exposes model files in Explorer. A named volume lets Docker manage the path. Grant the trainer write access and mount the same storage read-only for inference.

```powershell
New-Item -ItemType Directory -Force models
docker run --rm -v "${PWD}/models:/app/models" ml-training:v1
docker volume create ml-models
docker run --rm -v ml-models:/app/models ml-training:v1
docker run --rm -v ml-models:/app/models:ro python:3.11-slim ls /app/models
```


**Full saved reading** · [Lesson 16 · Package an ML workload](../../references/saved-course/lessons/16.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-03-containerizing-ml-model/README.md) · [Next lesson](../lesson-05-serving-models-with-fastapi/README.md)
