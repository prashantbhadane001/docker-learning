# 12.15 · Rollback strategy

No standalone project recovered for this lesson.

Restore the previous compatible IMAGE_TAG before pulling. Switching from 768-dimensional embeddings to a 384-dimensional model requires a compatible vector collection. Track model, schema, configuration and index versions together.

```powershell
docker compose pull
docker compose up -d
docker compose ps
docker compose logs --tail 100 backend
curl.exe --fail http://localhost:8000/health
```


[Related saved reading and practice](../../../references/saved-course/lessons/18.md) · [Lesson](../README.md)
