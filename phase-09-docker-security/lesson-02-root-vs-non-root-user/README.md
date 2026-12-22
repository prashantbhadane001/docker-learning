# 9.2 · Root vs non root user

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

Many base images start with UID 0. A process running as root inside the container has more power there. Install dependencies before USER appuser. Create the account with RUN useradd --create-home --uid 10001 appuser. After USER appuser, verify whoami returns appuser.

```powershell
docker run --rm python:3.12-slim whoami
docker build -t secure-app .
docker run --rm secure-app whoami
```


**Full saved reading** · [Lesson 15 · Protect credentials and limit permissions](../../references/saved-course/lessons/15.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-01-introduction-to-docker-security/README.md) · [Next lesson](../lesson-03-environment-variables-and-api-keys/README.md)
