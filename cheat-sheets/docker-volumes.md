# Docker Volumes

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/07.md)

```powershell
docker run --name d07-file alpine:3.21 sh -c 'echo prediction > /tmp/score'
docker cp d07-file:/tmp/score ./score-copy.txt
docker rm d07-file
docker run --rm alpine:3.21 cat /tmp/score
Get-Content ./score-copy.txt
```

```powershell
$env:POSTGRES_PASSWORD = [guid]::NewGuid().ToString('N')
docker volume create d07-records
docker run -d --name d07-one -e POSTGRES_PASSWORD -v d07-records:/var/lib/postgresql/data postgres:17
docker exec d07-one pg_isready -h 127.0.0.1 -U postgres
```

```powershell
docker exec d07-one psql -U postgres -c "CREATE TABLE runs (score int)"
docker exec d07-one psql -U postgres -c "INSERT INTO runs VALUES (87)"
docker inspect d07-one --format '{{json .Mounts}}'
docker stop d07-one
docker rm d07-one
docker run -d --name d07-two -e POSTGRES_PASSWORD -v d07-records:/var/lib/postgresql/data postgres:17
docker exec d07-two pg_isready -h 127.0.0.1 -U postgres
```

```powershell
docker exec d07-two psql -U postgres -c "SELECT * FROM runs"
docker stop d07-two
docker rm d07-two
Remove-Item Env:POSTGRES_PASSWORD
```

```powershell
New-Item -ItemType Directory -Path inputs -Force
Set-Content -Path inputs/sample.txt -Value 'invoice 42' -Encoding ascii
docker run --rm --mount "type=bind,source=$($PWD.Path)/inputs,target=/data,readonly" alpine:3.21 cat /data/sample.txt
```

```powershell
docker run --name d07-anon -v /data alpine:3.21 sh -c 'echo hello > /data/item'
$volumeName = docker inspect d07-anon --format '{{(index .Mounts 0).Name}}'
docker rm d07-anon
docker run --rm --mount "type=volume,source=$volumeName,target=/data,readonly" alpine:3.21 cat /data/item
```

```powershell
docker run -d --name d07-temp --tmpfs /scratch:rw,size=16m alpine:3.21 sleep 600
docker exec d07-temp sh -c 'echo page1 > /scratch/page'
docker restart d07-temp
docker exec d07-temp ls -la /scratch
docker stop d07-temp
docker rm d07-temp
```

```powershell
docker run -d --name d07-backup -v d07-records:/var/lib/postgresql/data postgres:17
docker exec d07-backup pg_isready -h 127.0.0.1 -U postgres
```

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
