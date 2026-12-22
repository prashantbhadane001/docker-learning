# 11.2 · Model training and inference

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

Training calls model.fit(X_train, y_train), writes model.joblib and exits. Inference loads the approved artifact once per process and calls predict for new features. Avoid repeating training every time an API starts.


```mermaid
flowchart TD
A[Dataset] --> B[Trainer]
B --> C[(Model storage)]
C --> D[Inference API]
E[Request] --> D
D --> F[Prediction]
```

**Full saved reading** · [Lesson 16 · Package an ML workload](../../references/saved-course/lessons/16.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-01-why-docker-for-ai-ml/README.md) · [Next lesson](../lesson-03-containerizing-ml-model/README.md)
