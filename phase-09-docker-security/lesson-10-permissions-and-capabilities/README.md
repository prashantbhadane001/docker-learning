# 9.10 · Permissions and capabilities

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

Linux capabilities divide privileged operations into smaller permissions. Drop unneeded capabilities, prevent privilege gains and avoid privileged mode. A Docker socket mount can grant extensive host control.

```powershell
docker run --cap-drop=ALL ai-backend:v1
docker run --security-opt no-new-privileges=true ai-backend:v1
```


**Full saved reading** · [Lesson 15 · Protect credentials and limit permissions](../../references/saved-course/lessons/15.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-09-docker-network-security/README.md) · [Next lesson](../lesson-11-security-best-practices/README.md)
