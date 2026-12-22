# 11.14 · Complete ML project

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

One image runs two commands. Trainer overrides CMD with python train.py. The API waits for service_completed_successfully before opening the model read-only. Use the sample with exactly 30 features. This exercise has no clinical use.


```mermaid
flowchart TD
A[Dataset] --> B[Random forest]
B --> C[Evaluation]
B --> D[(Model folder)]
D --> E[FastAPI]
F[30 input features] --> E
E --> G[Class and probability]
```

**Full saved reading** · [Lesson 16 · Package an ML workload](../../references/saved-course/lessons/16.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-13-ai-ml-production-best-practices/README.md) · [Next lesson](../lesson-15-errors-and-interview-questions/README.md)
