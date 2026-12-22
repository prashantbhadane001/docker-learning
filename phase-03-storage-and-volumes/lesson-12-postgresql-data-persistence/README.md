# 3.12 · PostgreSQL data persistence

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### PostgreSQL replacement lab

Use a fresh practice volume. Run the following commands in the same PowerShell session. The generated password is disposable and the database has no published host port.

```powershell
$env:POSTGRES_PASSWORD = [guid]::NewGuid().ToString('N')
docker volume create d07-records
docker run -d --name d07-one -e POSTGRES_PASSWORD -v d07-records:/var/lib/postgresql/data postgres:17
docker exec d07-one pg_isready -h 127.0.0.1 -U postgres
```

Repeat the readiness check until it reports accepting connections. Then write a record.

```powershell
docker exec d07-one psql -U postgres -c "CREATE TABLE runs (score int)"
docker exec d07-one psql -U postgres -c "INSERT INTO runs VALUES (87)"
docker inspect d07-one --format '{{json .Mounts}}'
docker stop d07-one
docker rm d07-one
docker run -d --name d07-two -e POSTGRES_PASSWORD -v d07-records:/var/lib/postgresql/data postgres:17
docker exec d07-two pg_isready -h 127.0.0.1 -U postgres
```

Once ready, read the row.

```powershell
docker exec d07-two psql -U postgres -c "SELECT * FROM runs"
docker stop d07-two
docker rm d07-two
Remove-Item Env:POSTGRES_PASSWORD
```

**Expected** • The second container returns 87. To delete this disposable database after practice, run `docker volume rm d07-records`. Keep it if you want to revisit the records.

**PostgreSQL detail** • The official 17 image declares a data volume. Omitting your named mount can create an anonymous volume. A replacement may show an empty database because it received a different volume. Inspect mounts before assuming data was erased. PostgreSQL 18 uses a different default layout. Check the image documentation before changing major versions.

**Full saved reading** · [Lesson 07 · Decide where data lives](../../references/saved-course/lessons/07.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-11-sharing-data-between-containers/README.md) · [Next lesson](../lesson-13-datasets-and-model-storage/README.md)
