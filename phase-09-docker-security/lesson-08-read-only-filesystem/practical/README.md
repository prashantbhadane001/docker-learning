# 9.8 · Read only filesystem

No standalone project recovered for this lesson.

The first touch should succeed. The second fails with Read-only file system. Temporary OCR files can live on /tmp. Mount ./models:/app/models:ro to stop accidental modification of weights.

```powershell
docker run --rm python:3.12-slim touch /test.txt
docker run --rm --read-only python:3.12-slim touch /test.txt
docker run --read-only --tmpfs /tmp ai-backend:v1
```


[Related saved reading and practice](../../../references/saved-course/lessons/15.md) · [Lesson](../README.md)
