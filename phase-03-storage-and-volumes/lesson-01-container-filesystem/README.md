# 3.1 · Container filesystem

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### A clean experiment without an image-declared volume

```powershell
docker run --name d07-file alpine:3.21 sh -c 'echo prediction > /tmp/score'
docker cp d07-file:/tmp/score ./score-copy.txt
docker rm d07-file
docker run --rm alpine:3.21 cat /tmp/score
Get-Content ./score-copy.txt
```

The new container reports no such file. The exported copy still says prediction. This experiment isolates the writable layer without PostgreSQL's automatic data volume.


- **Writable layer** lasts through stop and restart. Use it for disposable output.
- **Named volume** lives separately on the Docker host. Use one for database files or a reusable model cache.
- **Bind mount** exposes a chosen host path. Use it for code or datasets you edit locally. The mount hides existing image files at its target.
- **tmpfs** provides temporary memory-backed storage for Linux containers. Its files disappear on stop and count toward memory usage.

**Full saved reading** · [Lesson 07 · Decide where data lives](../../references/saved-course/lessons/07.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../../phase-02-images-and-containers/lesson-18-practical-and-common-errors/README.md) · [Next lesson](../lesson-02-data-persistence/README.md)
