# 2.7 · Container lifecycle

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Pick a command by the current state

```mermaid
stateDiagram-v2
    [*] --> Created: create
    Created --> Running: start
    Running --> Paused: pause
    Paused --> Running: unpause
    Running --> Exited: finish or stop
    Exited --> Running: start
    Exited --> [*]: remove
```

A container can also show Restarting while a restart policy retries a failed process. Inspect its logs before increasing the retry count.

**Full saved reading** · [Lesson 06 · Manage a container through its lifecycle](../../references/saved-course/lessons/06.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-06-docker-run/README.md) · [Next lesson](../lesson-08-docker-ps-and-images/README.md)
