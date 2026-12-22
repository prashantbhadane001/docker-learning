# 11.15 · Errors and interview questions

No standalone project recovered for this lesson.

For FileNotFoundError check training status and mounts. CUDA unavailable suggests missing passthrough or CPU wheels. CUDA OOM may need a smaller batch, shorter input or fewer concurrent requests. Exit 137 means SIGKILL. Check OOMKilled before attributing it to RAM. For inconsistent versions compare training and serving packages.

```powershell
docker compose logs trainer
docker compose run --rm --no-deps api ls -la /app/models
docker inspect container_name --format "{{.State.OOMKilled}}"
docker compose exec api pip show scikit-learn
```


[Related saved reading and practice](../../../references/saved-course/lessons/16.md) · [Lesson](../README.md)
