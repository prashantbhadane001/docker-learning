# 3.7 · Tmpfs mounts

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Temporary memory-backed storage

```powershell
docker run -d --name d07-temp --tmpfs /scratch:rw,size=16m alpine:3.21 sleep 600
docker exec d07-temp sh -c 'echo page1 > /scratch/page'
docker restart d07-temp
docker exec d07-temp ls -la /scratch
docker stop d07-temp
docker rm d07-temp
```

The directory is empty after restart. Use tmpfs when the program can recreate its temporary intermediate files. Account for RAM use when rendering large PDF pages.

**Full saved reading** · [Lesson 07 · Decide where data lives](../../references/saved-course/lessons/07.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-06-bind-mounts/README.md) · [Next lesson](../lesson-08-volumes-vs-bind-mounts/README.md)
