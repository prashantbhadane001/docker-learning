# 11.15 · Errors and interview questions

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

For FileNotFoundError check training status and mounts. CUDA unavailable suggests missing passthrough or CPU wheels. CUDA OOM may need a smaller batch, shorter input or fewer concurrent requests. Exit 137 means SIGKILL. Check OOMKilled before attributing it to RAM. For inconsistent versions compare training and serving packages.

```powershell
docker compose logs trainer
docker compose run --rm --no-deps api ls -la /app/models
docker inspect container_name --format "{{.State.OOMKilled}}"
docker compose exec api pip show scikit-learn
```


**Full saved reading** · [Lesson 16 · Package an ML workload](../../references/saved-course/lessons/16.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-14-complete-ml-project/README.md) · [Next lesson](../../phase-12-docker-registry-and-cicd/lesson-01-docker-registry/README.md)
