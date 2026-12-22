# 11.13 · AI ML production best practices

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

Track model and image versions separately. Keep compatible dependencies, load once per worker, measure memory before increasing worker count. Four processes with a 4 GB model could consume around 16 GB in separate copies. A readiness endpoint should report 503 while loading. Monitor throughput and latency alongside CPU and GPU use.

```powershell
docker stats
nvidia-smi
```


**Full saved reading** · [Lesson 16 · Package an ML workload](../../references/saved-course/lessons/16.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-12-managing-large-ai-images/README.md) · [Next lesson](../lesson-14-complete-ml-project/README.md)
