# 11.12 · Managing large AI images

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

Inspect which packages and model files dominate the image. Split training and inference requirements, exclude datasets and checkpoints, install dependencies before copying source and use CPU wheels for CPU-only services. Example Dockerfile instruction is RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu.

**Full saved reading** · [Lesson 16 · Package an ML workload](../../references/saved-course/lessons/16.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-11-dockerizing-rag-application/README.md) · [Next lesson](../lesson-13-ai-ml-production-best-practices/README.md)
