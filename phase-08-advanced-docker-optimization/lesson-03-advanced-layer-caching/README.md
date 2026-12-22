# 8.3 · Advanced layer caching

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Experiment A · Change only the code

Change 0.90 to 0.91 and rebuild. With the same builder and a warm cache, pip should be skipped. Moving `COPY . .` above pip makes even a prompt edit part of the installation step's inputs.

**Full saved reading** · [Lesson 05 · Layers, build cache and versioning](../../references/saved-course/lessons/05.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-02-image-size-optimization/README.md) · [Next lesson](../lesson-04-buildkit-and-cache-mounts/README.md)
