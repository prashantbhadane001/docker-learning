# 10.8 · Container scaling

> Outline plus related reading. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Four-service assignment

Design a RAG chatbot with the same FastAPI, PostgreSQL and Redis services plus Qdrant. Publish only the API on host port 9000. Add a separate volume for Qdrant. Set QDRANT_URL to http://qdrant:6333 for the API. Avoid reusing records for vector storage.

**Self-check** • Can you identify the service that requires a Dockerfile, two services that own persistent data and the service intended as a disposable cache? FastAPI builds locally. PostgreSQL and Qdrant need their own data directories. Redis can be rebuilt from the database for this use case.

**Full saved reading** · [Lesson 11 · Build a chat history API](../../references/saved-course/lessons/11.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-07-gpu-configuration/README.md) · [Next lesson](../lesson-09-compose-profiles/README.md)
