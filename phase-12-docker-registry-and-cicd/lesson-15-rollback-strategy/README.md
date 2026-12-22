# 12.15 · Rollback strategy

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

Restore the previous compatible IMAGE_TAG before pulling. Switching from 768-dimensional embeddings to a 384-dimensional model requires a compatible vector collection. Track model, schema, configuration and index versions together.

```powershell
docker compose pull
docker compose up -d
docker compose ps
docker compose logs --tail 100 backend
curl.exe --fail http://localhost:8000/health
```


**Full saved reading** · [Lesson 18 · Deploy and roll back](../../references/saved-course/lessons/18.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-14-continuous-deployment/README.md) · [Next lesson](../lesson-16-complete-ml-cicd-project/README.md)
