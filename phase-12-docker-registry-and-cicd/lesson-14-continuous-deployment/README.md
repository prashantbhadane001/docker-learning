# 12.14 · Continuous deployment

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

Set IMAGE_TAG on the server and use image ghcr.io/prashant/ai-backend:${IMAGE_TAG}. Pull fetches layers. Up reconciles containers. Restart alone keeps the previous image.

```powershell
docker compose pull
docker compose up -d
```


**Full saved reading** · [Lesson 18 · Deploy and roll back](../../references/saved-course/lessons/18.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-13-automated-security-scanning/README.md) · [Next lesson](../lesson-15-rollback-strategy/README.md)
