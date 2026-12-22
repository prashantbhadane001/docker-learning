# 12.1 · Docker registry

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

A registry holds packaged images. Your laptop builds one image and authorized test and production machines pull the same release. External services and credentials still need provisioning.


```mermaid
flowchart TD
A[Laptop] --> B[Image]
B --> C[Registry]
C --> D[Testing]
C --> E[Production]
```

**Full saved reading** · [Lesson 17 · Registry and continuous integration](../../references/saved-course/lessons/17.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../../phase-11-docker-for-ai-ml-genai/lesson-15-errors-and-interview-questions/README.md) · [Next lesson](../lesson-02-registry-repository-image-tag/README.md)
