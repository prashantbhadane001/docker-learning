# 7.5 · Add

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### COPY and ADD

```dockerfile
COPY src/ ./src/
COPY model.pkl /models/
ADD dataset.tar.gz /data/
```

The first two copy files. ADD can unpack supported local tar archives and fetch remote sources. Prefer COPY for normal project files. Inspect the context and .dockerignore before investigating a missing source.

**Full saved reading** · [Lesson 13 · Write a Dockerfile from the startup command](../../references/saved-course/lessons/13.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-04-copy/README.md) · [Next lesson](../lesson-06-copy-vs-add/README.md)
