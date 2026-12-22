# 11.11 · Dockerizing RAG application

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

For ingestion, store the PDF, queue work, extract text, split, embed, then write vectors and metadata. For a query, embed the question, filter by authorization, retrieve context and send it to the LLM. Redis handles jobs, PostgreSQL owns metadata and Qdrant owns vectors. The backend must read its password file explicitly.


```mermaid
flowchart TD
A[User] --> B[FastAPI]
B --> C[PostgreSQL]
B --> D[Redis queue]
D --> E[Worker]
E --> F[Embeddings]
F --> G[(Qdrant)]
B --> G
G --> H[Authorized context]
H --> I[Ollama]
I --> B
```

**Full saved reading** · [Lesson 16 · Package an ML workload](../../references/saved-course/lessons/16.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-10-vector-databases/README.md) · [Next lesson](../lesson-12-managing-large-ai-images/README.md)
