# 8.9 · Disk management and cleanup

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Layers and disk usage

Suppose a common base occupies 150 MB and three projects add 300, 500 and 250 MB. The images total 1,500 MB if you sum their apparent sizes. With the base stored once the example uses 1,200 MB. Actual storage depends on compression, deduplication and build cache. Loaded models in separate processes may still consume memory independently.

COPY and RUN can add filesystem changes. CMD, ENTRYPOINT, ENV and EXPOSE store configuration. When an application changes an existing image file, copy-on-write storage keeps the original lower layer intact and writes the modification in the container's upper layer.

```mermaid
flowchart TD
    A[Change application code] --> B[Reuse dependency copy]
    B --> C[Reuse installation]
    C --> D[Copy updated application]
    E[Change requirements] --> F[Re-evaluate installation]
    F --> D
```


Image layers store filesystem changes. Containers share those read-only layers. The build cache lets the builder reuse results when inputs are unchanged. Look for `CACHED` next to pip during the v2 build.

**Full saved reading** · [Lesson 05 · Layers, build cache and versioning](../../references/saved-course/lessons/05.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-08-multi-platform-amd64-arm64/README.md) · [Next lesson](../lesson-10-build-optimization-ml-project/README.md)
