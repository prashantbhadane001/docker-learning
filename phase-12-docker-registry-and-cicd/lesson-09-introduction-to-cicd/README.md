# 12.9 · Introduction to CI/CD

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

CI builds and tests each change. Continuous delivery prepares an approved release. Continuous deployment automatically applies passing changes. For a RAG reranker, check retrieval quality and response shape before publication.


```mermaid
flowchart TD
A[Push] --> B[Build and test]
B --> C{Passed?}
C -->|No| D[Report logs]
C -->|Yes| E[Scan and publish]
E --> F[Deploy]
F --> G{Healthy?}
G -->|No| H[Investigate rollback]
G -->|Yes| I[Release]
```

**Full saved reading** · [Lesson 17 · Registry and continuous integration](../../references/saved-course/lessons/17.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-08-aws-ecr/README.md) · [Next lesson](../lesson-10-github-actions-fundamentals/README.md)
