# 9.9 · Docker network security

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

Publish FastAPI on 127.0.0.1:8000:8000 for local testing. Keep database ports unpublished. Place Redis and PostgreSQL on a private internal network. Connect the API to both networks for external AI calls. Use postgres:5432 and redis:6379 inside Compose.

**Full saved reading** · [Lesson 15 · Protect credentials and limit permissions](../../references/saved-course/lessons/15.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-08-read-only-filesystem/README.md) · [Next lesson](../lesson-10-permissions-and-capabilities/README.md)
