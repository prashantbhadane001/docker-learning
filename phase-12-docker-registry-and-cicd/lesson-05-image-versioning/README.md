# 12.5 · Image versioning

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

Release 1.0.1 can fix a parser bug. Version 1.1.0 can add PDF support. Breaking API changes may require 2.0.0. latest points at whichever image received that label. Retain immutable digests for exact rollback.

```powershell
docker build -t prashant/ai-chatbot:2.0.0 .
docker tag prashant/ai-chatbot:2.0.0 prashant/ai-chatbot:latest
docker push prashant/ai-chatbot:latest
```


**Full saved reading** · [Lesson 17 · Registry and continuous integration](../../references/saved-course/lessons/17.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-04-login-tag-push-pull/README.md) · [Next lesson](../lesson-06-public-vs-private-registry/README.md)
