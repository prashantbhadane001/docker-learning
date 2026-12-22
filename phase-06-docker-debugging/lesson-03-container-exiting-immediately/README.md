# 6.3 · Container exiting immediately

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Read exit codes carefully

0 typically means successful completion. 1 often indicates an application exception. 137 commonly follows SIGKILL, while 143 commonly follows SIGTERM. A forced stop can also produce 137. Check memory evidence before assuming a model exceeded its limit.

```powershell
docker stats --no-stream
docker inspect --format '{{.State.OOMKilled}}' $(docker compose ps -aq api)
```

For a stopped service, exec is unavailable. Use logs and inspect. Record the symptom, evidence, cause, fix and successful request.

**Full saved reading** · [Lesson 12 · Diagnose failures in order](../../references/saved-course/lessons/12.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-02-container-not-starting/README.md) · [Next lesson](../lesson-04-understanding-exit-codes/README.md)
