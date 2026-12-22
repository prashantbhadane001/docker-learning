# 7.12 · ENV

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### ARG and ENV

Use ARG before FROM to select a Python version. To refer to that same build argument later within a stage, redeclare ARG inside it. Use ENV for runtime defaults. A runtime override takes precedence when a container is created.

```dockerfile
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
```

These settings help logs appear immediately and prevent Python writing .pyc files. Keep passwords out of both ARG and ENV in the image.

**Full saved reading** · [Lesson 13 · Write a Dockerfile from the startup command](../../references/saved-course/lessons/13.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-11-run-vs-cmd-vs-entrypoint/README.md) · [Next lesson](../lesson-13-arg/README.md)
