# Phase 3 · Storage and networking

[Course index](../README.md)

**Goal** • Replace a database container without losing a row. Then connect to a service that has no published port.

## 07 · Decide where data lives

- **Writable layer** lasts through stop and restart. Use it for disposable output.
- **Named volume** lives separately on the Docker host. Use one for database files or a reusable model cache.
- **Bind mount** exposes a chosen host path. Use it for code or datasets you edit locally. The mount hides existing image files at its target.
- **tmpfs** provides temporary memory-backed storage for Linux containers. Its files disappear on stop and count toward memory usage.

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

### Bind a local file

From a practice directory, share just the input folder with a temporary Linux container.

```powershell
New-Item -ItemType Directory -Path inputs -Force
Set-Content -Path inputs/sample.txt -Value 'invoice 42' -Encoding ascii
docker run --rm --mount "type=bind,source=$($PWD.Path)/inputs,target=/data,readonly" alpine:3.21 cat /data/sample.txt
```

Edit the local text and repeat the last command. The container sees the new file without an image build. A running Python process may still need to reload it.

## 08 · Choose the address from the client's point of view

On an ordinary bridge network, localhost means the machine or container running the client. A service name gives another container a stable address even if its IP changes.

```powershell
docker network create d08-net
docker run -d --name d08-cache --network d08-net redis:7-alpine
docker network inspect d08-net
docker run --rm --network d08-net redis:7-alpine redis-cli -h d08-cache ping
```

Expect PONG once Redis is ready. The second container runs only a client. Docker DNS translates d08-cache into the server's address.

**Break it deliberately** • Replace d08-cache with localhost in the last command. The client looks inside its own container and normally gets connection refused. Restore the server name.

### Which port should I use?

- Browser on Windows visiting a published API • `127.0.0.1:8080` for a mapping of `127.0.0.1:8080:8000`.
- API talking to Redis on the same network • `d08-cache:6379`. No host port required.
- Container contacting a laptop service on Docker Desktop • `host.docker.internal` and the service's reachable port.
- Uvicorn inside an API container • listen on `0.0.0.0` so the Docker network can reach it.

A user-defined bridge fits one host. Host networking shares the host stack where supported. None isolates a process from external networking. Overlay networks can span hosts in a configured cluster.

```powershell
docker stop d08-cache
docker rm d08-cache
docker network rm d08-net
```

**Checkpoint** • If PostgreSQL is published as 5433 on your laptop and listens on 5432 inside a service called db, another service uses `db:5432`. A laptop client uses `127.0.0.1:5433`.

[Docker storage](https://docs.docker.com/engine/storage/) · [PostgreSQL image](https://hub.docker.com/_/postgres) · [Bridge networks](https://docs.docker.com/engine/network/drivers/bridge/)

[Phase 4 · Compose and the chat API](04-compose-and-the-chat-api.md)
