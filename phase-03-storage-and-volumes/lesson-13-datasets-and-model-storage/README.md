# 3.13 · Datasets and model storage

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Bind a local file

From a practice directory, share just the input folder with a temporary Linux container.

```powershell
New-Item -ItemType Directory -Path inputs -Force
Set-Content -Path inputs/sample.txt -Value 'invoice 42' -Encoding ascii
docker run --rm --mount "type=bind,source=$($PWD.Path)/inputs,target=/data,readonly" alpine:3.21 cat /data/sample.txt
```

Edit the local text and repeat the last command. The container sees the new file without an image build. A running Python process may still need to reload it.

**Full saved reading** · [Lesson 07 · Decide where data lives](../../references/saved-course/lessons/07.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-12-postgresql-data-persistence/README.md) · [Next lesson](../lesson-14-volume-backup-and-restore/README.md)
