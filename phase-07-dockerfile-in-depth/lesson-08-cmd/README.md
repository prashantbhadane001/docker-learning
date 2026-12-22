# 7.8 · CMD

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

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

**Full saved reading** · [Lesson 13 · Write a Dockerfile from the startup command](../../references/saved-course/lessons/13.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-07-run/README.md) · [Next lesson](../lesson-09-entrypoint/README.md)
