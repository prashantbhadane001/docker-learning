# 9.1 · Introduction to Docker security

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

A RAG project may contain .env, AWS credentials, private PDFs and datasets. COPY . . can include them in the image when the build context contains them. Restrict the context and explicitly copy only application files. Audit the image before sharing it.

**Full saved reading** · [Lesson 15 · Protect credentials and limit permissions](../../references/saved-course/lessons/15.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../../phase-08-advanced-docker-optimization/lesson-10-build-optimization-ml-project/README.md) · [Next lesson](../lesson-02-root-vs-non-root-user/README.md)
