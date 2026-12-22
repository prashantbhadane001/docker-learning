# 9.10 · Permissions and capabilities

No standalone project recovered for this lesson.

Linux capabilities divide privileged operations into smaller permissions. Drop unneeded capabilities, prevent privilege gains and avoid privileged mode. A Docker socket mount can grant extensive host control.

```powershell
docker run --cap-drop=ALL ai-backend:v1
docker run --security-opt no-new-privileges=true ai-backend:v1
```


[Related saved reading and practice](../../../references/saved-course/lessons/15.md) · [Lesson](../README.md)
