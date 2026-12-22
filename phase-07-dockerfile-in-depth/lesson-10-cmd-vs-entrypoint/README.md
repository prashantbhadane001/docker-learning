# 7.10 · CMD vs ENTRYPOINT

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### CMD and ENTRYPOINT through an actual prediction script

Create predict.py in a fresh folder.

```python
import sys
print("Selected model:", sys.argv[1])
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

| Invocation after the image | Effective command |
|---|---|
| No arguments | python predict.py gemma |
| llama | python predict.py llama |
| mistral | python predict.py mistral |

With only `CMD ["python", "predict.py", "gemma"]`, an argument of llama replaces the entire default and Docker looks for an executable called llama. Use CMD alone for a service that may need a debugging override. Use an exec-form ENTRYPOINT with CMD when callers mainly supply arguments to a known tool.

**Full saved reading** · [Lesson 13 · Write a Dockerfile from the startup command](../../references/saved-course/lessons/13.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-09-entrypoint/README.md) · [Next lesson](../lesson-11-run-vs-cmd-vs-entrypoint/README.md)
