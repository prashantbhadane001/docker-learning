# 12.5 · Image versioning

No standalone project recovered for this lesson.

Release 1.0.1 can fix a parser bug. Version 1.1.0 can add PDF support. Breaking API changes may require 2.0.0. latest points at whichever image received that label. Retain immutable digests for exact rollback.

```powershell
docker build -t prashant/ai-chatbot:2.0.0 .
docker tag prashant/ai-chatbot:2.0.0 prashant/ai-chatbot:latest
docker push prashant/ai-chatbot:latest
```


[Related saved reading and practice](../../../references/saved-course/lessons/17.md) · [Lesson](../README.md)
