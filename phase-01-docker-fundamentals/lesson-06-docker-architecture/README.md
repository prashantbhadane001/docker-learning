# 1.6 · Docker architecture

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Trace one request

```mermaid
sequenceDiagram
    participant C as Docker CLI
    participant D as Docker daemon
    participant R as Registry
    participant T as Runtime
    C->>D: Request a new container
    opt Image missing
        D->>R: Fetch missing image content
        R-->>D: Manifest and layers
    end
    D->>D: Prepare filesystem and network
    D->>T: Start the configured process
    T-->>D: Report task status
    D-->>C: Return container information
```

**Full saved reading** · [Lesson 03 · Follow a Docker command](../../references/saved-course/lessons/03.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-05-virtual-environment-vs-docker/README.md) · [Next lesson](../lesson-07-docker-engine-and-daemon/README.md)
