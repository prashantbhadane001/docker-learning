# 9.3 · Environment variables and API keys

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

Keep OPENAI_API_KEY out of Python and Dockerfile ENV. Read os.getenv("OPENAI_API_KEY") at runtime and print only bool(api_key). Exclude .env from Git and the build context. Expose only empty values in .env.example. Docker administrators can inspect runtime variables.

```powershell
docker run --rm --env-file .env secure-app
```


**Full saved reading** · [Lesson 15 · Protect credentials and limit permissions](../../references/saved-course/lessons/15.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-02-root-vs-non-root-user/README.md) · [Next lesson](../lesson-04-docker-secrets/README.md)
