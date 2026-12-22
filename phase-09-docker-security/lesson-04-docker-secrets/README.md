# 9.4 · Docker secrets

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

Grant the api service access to openai_key. Map it to ./secrets/openai_key.txt under top-level secrets. The service reads Path("/run/secrets/openai_key").read_text().strip(). A local Compose secret still needs a protected source file. Redis has no access unless explicitly granted.

```powershell
docker compose up --build
```



```mermaid
flowchart TD
A[Secret file] --> B[Compose]
B --> C[API reads mounted file]
B --> D[Redis receives no secret]
```

**Full saved reading** · [Lesson 15 · Protect credentials and limit permissions](../../references/saved-course/lessons/15.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-03-environment-variables-and-api-keys/README.md) · [Next lesson](../lesson-05-docker-build-secrets/README.md)
