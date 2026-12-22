# 9.5 · Docker build secrets

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

A private package repository may require a token during build. Use RUN --mount=type=secret,id=pip_config,target=/etc/pip.conf,required=true pip install --no-cache-dir -r requirements.txt. Avoid printing or copying credentials. Runtime keys belong in separate secrets.

```powershell
docker build --secret id=pip_config,src=./secrets/pip.conf -t private-app .
```


**Full saved reading** · [Lesson 15 · Protect credentials and limit permissions](../../references/saved-course/lessons/15.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-04-docker-secrets/README.md) · [Next lesson](../lesson-06-trusted-base-images/README.md)
