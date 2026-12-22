# 3.10 · Volume management commands

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Anonymous volume experiment

```powershell
docker run --name d07-anon -v /data alpine:3.21 sh -c 'echo hello > /data/item'
$volumeName = docker inspect d07-anon --format '{{(index .Mounts 0).Name}}'
docker rm d07-anon
docker run --rm --mount "type=volume,source=$volumeName,target=/data,readonly" alpine:3.21 cat /data/item
```

The generated volume still holds hello. A later container needs the original name to reconnect. Confirm the name using `docker volume inspect $volumeName`. To remove only this disposable volume, run `docker volume rm $volumeName` after verifying its identity.

**Full saved reading** · [Lesson 07 · Decide where data lives](../../references/saved-course/lessons/07.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-09-read-only-mounts/README.md) · [Next lesson](../lesson-11-sharing-data-between-containers/README.md)
