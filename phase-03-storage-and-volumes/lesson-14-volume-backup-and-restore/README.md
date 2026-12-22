# 3.14 · Volume backup and restore

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Backup and restore the PostgreSQL lab

Use this exercise if you retained d07-records. It assumes the local practice image and its default local socket authentication. Keep the backup outside the volume. Avoid sending binary dump data through older PowerShell text redirection.

```powershell
docker run -d --name d07-backup -v d07-records:/var/lib/postgresql/data postgres:17
docker exec d07-backup pg_isready -h 127.0.0.1 -U postgres
```

Once ready, create a logical dump and restore it into a fresh database called restore_check.

```powershell
docker exec d07-backup pg_dump -U postgres -Fc -f /tmp/runs.dump postgres
docker cp d07-backup:/tmp/runs.dump ./runs.dump
docker exec d07-backup createdb -U postgres restore_check
docker cp ./runs.dump d07-backup:/tmp/restore.dump
docker exec d07-backup pg_restore -U postgres -d restore_check /tmp/restore.dump
docker exec d07-backup psql -U postgres -d restore_check -c "SELECT * FROM runs"
docker stop d07-backup
docker rm d07-backup
```

Expect 87 in the restored database. A production recovery rehearsal should also use an independent host and protected backup storage.

**Troubleshooting** • Empty data often means the volume name, project name or target path changed. Inspect mounts first. A missing bind source must exist before using --mount. For permission errors, compare the container's user with the directory owner. A volume can preserve accidental deletions too, which is why a separate tested backup matters.

**Full saved reading** · [Lesson 07 · Decide where data lives](../../references/saved-course/lessons/07.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-13-datasets-and-model-storage/README.md) · [Next lesson](../lesson-15-practical-and-common-errors/README.md)
