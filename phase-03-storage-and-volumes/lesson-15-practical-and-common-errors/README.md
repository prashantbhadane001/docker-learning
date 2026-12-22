# 3.15 · Practical and common errors

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Predict the outcome before removing anything

Imagine a document worker saves three files. A temporary conversion goes under /tmp, a model cache goes into a named volume and an extracted Markdown file goes into a bind-mounted Windows directory. Which should survive replacement? Check the actual mount behind each directory.

| Storage | Stop and start | Remove container | Who chooses the location? |
|---|---|---|---|
| Ordinary writable layer | Kept | Lost | Docker |
| Named volume | Kept | Kept until deleted | Docker |
| Bind mount | Kept | Host files remain | You |
| tmpfs | Cleared | Cleared | Memory-backed mount |

On Docker Desktop, Linux volumes live inside Docker's Linux environment. Use Docker commands to inspect and manage them. Do not edit the database's raw files in the VM.

**Full saved reading** · [Lesson 07 · Decide where data lives](../../references/saved-course/lessons/07.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-14-volume-backup-and-restore/README.md) · [Next lesson](../../phase-04-docker-networking/lesson-01-networking-fundamentals/README.md)
