# 9.8 · Read only filesystem

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

The first touch should succeed. The second fails with Read-only file system. Temporary OCR files can live on /tmp. Mount ./models:/app/models:ro to stop accidental modification of weights.

```powershell
docker run --rm python:3.12-slim touch /test.txt
docker run --rm --read-only python:3.12-slim touch /test.txt
docker run --read-only --tmpfs /tmp ai-backend:v1
```


**Full saved reading** · [Lesson 15 · Protect credentials and limit permissions](../../references/saved-course/lessons/15.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-07-image-vulnerability-scanning/README.md) · [Next lesson](../lesson-09-docker-network-security/README.md)
