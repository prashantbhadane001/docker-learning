# 2.2 · Docker container

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Edit, restart and rebuild

Change the threshold to 0.9 and the version label to 2.0. Save the file. Before running the next block, write down the result you expect for each container.

```powershell
docker start -a predictor-1
docker run --name predictor-4 ml-predictor:v1
docker build -t ml-predictor:v2 .
docker run --name predictor-5 ml-predictor:v2
docker start -a predictor-1
docker run --rm ml-predictor:v2 cat app.py
docker run --rm ml-predictor:v2 ls -la
docker run --rm ml-predictor:v2 python --version
```

The sequence is high, high, low, high. The new v1 container still starts from the old snapshot. The v2 container alone uses the changed threshold. The last three commands replace CMD to inspect the same image.

| Change | Action |
|---|---|
| Temporary stop | Start the existing container |
| Process needs a fresh start | Restart |
| Source copied during build | Rebuild and recreate |
| Port, mount or environment changed | Recreate with new settings |
| Image updated in registry | Pull the intended release and recreate |
| Bind-mounted Python edited | Reload the process if required |

If Docker cannot find the Dockerfile, use `Get-Location` and `Get-ChildItem` to check the extension. For Dockerfile.dev, use `docker build -f Dockerfile.dev -t ml-predictor:dev .`. If the source lives under src, use `COPY src/app.py .`.

```powershell
docker rm predictor-1 predictor-2 predictor-3 predictor-4 predictor-5
```

**Full saved reading** · [Lesson 04 · Dockerfile, image and container](../../references/saved-course/lessons/04.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-01-docker-image/README.md) · [Next lesson](../lesson-03-dockerfile-vs-image-vs-container/README.md)
