# 8.8 · Multi platform AMD64 ARM64

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Identity and reproducibility

```powershell
docker pull python:3.11-slim
docker images --digests
docker image inspect python:3.11-slim --format '{{.Id}}'
docker image inspect python:3.11-slim --format '{{json .RepoDigests}}'
docker build --pull --no-cache -t cache-demo:fresh .
```

The image ID identifies local image configuration. A published digest can identify a registry manifest or a multi-platform index. They often differ. A local build may have no repository digest. A tag can move to a new image and existing containers still reference their original image.

**Challenge** • Take a Python RAG service with a 3 GB venv and 5 GB local model. Separate dependencies from source, decide where the model belongs and check whether a prompt edit triggers pip. Record the evidence from the build log.

**Full saved reading** · [Lesson 05 · Layers, build cache and versioning](../../references/saved-course/lessons/05.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-07-dockerignore-best-practices/README.md) · [Next lesson](../lesson-09-disk-management-and-cleanup/README.md)
