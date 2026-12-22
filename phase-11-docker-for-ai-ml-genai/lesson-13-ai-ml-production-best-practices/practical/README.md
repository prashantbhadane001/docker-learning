# 11.13 · AI ML production best practices

No standalone project recovered for this lesson.

Track model and image versions separately. Keep compatible dependencies, load once per worker, measure memory before increasing worker count. Four processes with a 4 GB model could consume around 16 GB in separate copies. A readiness endpoint should report 503 while loading. Monitor throughput and latency alongside CPU and GPU use.

```powershell
docker stats
nvidia-smi
```


[Related saved reading and practice](../../../references/saved-course/lessons/16.md) · [Lesson](../README.md)
