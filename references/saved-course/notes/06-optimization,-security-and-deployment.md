# Phase 6 · Optimization, security and deployment

[Course index](../README.md)

**New practice beyond Lesson 13** • Use the chat API as a starting point. Record actual measurements from your machine. The release exercises describe a deployment plan and do not publish anything.

## 14 · Reduce image size with a second build stage

A compiler can be necessary to install a package from source. The running service often needs only the compiled package and any runtime libraries. Each FROM starts a stage. COPY --from brings selected files forward.

Save this as Dockerfile.multi beside the chat API Dockerfile. This example includes a compiler deliberately so you can see which stage contains it.

```dockerfile
FROM python:3.11-slim AS builder
RUN apt-get update && apt-get install -y --no-install-recommends build-essential
RUN python -m venv /opt/venv
COPY requirements.txt /tmp/requirements.txt
RUN /opt/venv/bin/pip install --no-cache-dir -r /tmp/requirements.txt

FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
COPY app.py .
USER 10001
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

```powershell
docker build --target builder -f Dockerfile.multi -t d14:builder .
docker build -f Dockerfile.multi -t d14:runtime .
docker image ls d14
docker run --rm d14:runtime python -c "import psycopg, redis, fastapi, shutil; print(shutil.which('gcc'))"
```

**Check** • Imports should succeed and gcc should report None. Compare both images with the original single-stage API. Prebuilt wheels may make the original simpler image equally small or smaller. Keep Python, architecture and system libraries compatible between stages. If a native import fails, inspect missing shared libraries.

## 15 · Protect credentials and limit permissions

The lab uses environment variables for local convenience. A runtime secret can instead appear as a file available only to a selected service. In an isolated practice folder, create a dummy file named demo.txt and a compose.yaml with this content.

```yaml
services:
  reader:
    image: python:3.11-slim
    secrets: [demo]
    command: ["python", "-c", "from pathlib import Path; print(Path('/run/secrets/demo').is_file())"]
secrets:
  demo:
    file: ./demo.txt
```

```powershell
Set-Content demo.txt 'dummy-value'
docker compose run --rm reader
```

Expect True. The program checks presence without printing contents. Local file-based secrets still need protection on the host. For an authenticated package install, use a BuildKit secret mount during RUN. Avoid putting credentials in ARG, ENV or COPY. Keep real files out of Git and the build context.

**Audit the chat API** • Check the runtime UID with `docker compose exec api id`. Only the API should publish a port. Review image scans, update base images and lock tested dependencies before release.

## 16 · Package an ML workload

A training container writes a model. An inference container loads a known model version. A cache stores files that can be downloaded again. Decide which data is expensive to recreate and which needs an independent backup.

### CPU exercise

```powershell
docker volume create d16-model
docker run --rm -v d16-model:/models python:3.11-slim python -c "from pathlib import Path; Path('/models/threshold').write_text('0.85')"
docker run --rm -v d16-model:/models:ro python:3.11-slim python -c "from pathlib import Path; t=float(Path('/models/threshold').read_text()); print(0.9 >= t)"
```

Expect True. The first process produces a tiny parameter file and the second consumes it read-only. This simulates artifact handoff. For real models, record the model revision, tokenizer, preprocessing and evaluation metrics together. Measure load time, first request latency, steady-state latency and memory per worker.

**Optional GPU path** • On compatible Windows systems check the NVIDIA driver and Docker Desktop WSL 2 backend first. Follow the linked GPU validation command before adding a model. Use an appropriate CUDA-enabled framework image with `--gpus all` and verify device availability from the framework. If memory runs out, measure worker count and batch size first. Check GPU usage separately from Docker stats.

## 17 · Registry and continuous integration

A registry stores built images. CI runs checks for each change. Build one candidate, verify it and promote that same artifact by digest so staging and production run identical content.

### Local release rehearsal

From labs/chat-api in a Git checkout with committed changes, run the following.

```powershell
$revision = git rev-parse --short HEAD
docker build --pull -t "chat-api:$revision" .
docker run --rm "chat-api:$revision" python -c "import fastapi, psycopg, redis, uvicorn"
docker image inspect "chat-api:$revision" --format '{{.Id}}'
```

An import check alone cannot prove the database is reachable. Run the Phase 4 POST and GET checks on a disposable stack before promoting a candidate.

**Registry sequence** • For an authorized release, sign in with `docker login`, use `docker tag` to add a registry and repository prefix, then `docker push` the versioned reference. Save the returned digest with the commit and migration version. Public repositories expose the packaged content. Keep publishing credentials out of pull request jobs.

**CI exercise** • The GitHub copy includes a local build and smoke test workflow. It starts disposable services, checks the database and cache responses and cleans up. Read the workflow before enabling Actions. Extend it with a separate approved release job for your own registry.

## 18 · Deploy and roll back

A Linux VM with Compose is a useful starting point for one host. Keep PostgreSQL and Redis internal. A reverse proxy on the host can accept HTTPS and forward requests to the API on loopback. In a containerized proxy, use the API service name on a shared network.

1. Record the previous known-good image digest and database schema. Take a database backup and restore it to an isolated database before relying on it.
2. Prepare a separate production Compose file. Replace the API build setting with the approved registry image pinned by digest. Provide runtime secrets, restart policy, log rotation and measured resource limits.
3. Validate the configuration. Pull the candidate. Check migration compatibility before replacing the API.
4. Check readiness and send a synthetic request. Compare errors, latency, memory and database connections with the previous release.
5. If checks fail, restore the previous digest and recreate the API only when the schema remains compatible. Otherwise use the tested migration recovery plan.

### Rehearse locally with a separate project

Run from the lab directory with .env already configured and port 8099 free. The new project name gives the rehearsal its own volume.

```powershell
$env:APP_PORT = '8099'
docker compose -p chat-rehearsal up --build -d
docker compose -p chat-rehearsal ps -a
docker compose -p chat-rehearsal logs --tail=30 api
```

Once ready, request `http://127.0.0.1:8099/messages`. Use `docker compose -p chat-rehearsal down` and `Remove-Item Env:APP_PORT` when finished. The rehearsal volume remains available. Consider orchestration when you need to schedule across hosts, recover from host failure or coordinate rolling updates.

## Capstone · Build an independent document assistant

Extend the chat lab in four milestones.

1. Add an upload endpoint. Store document metadata in PostgreSQL and the original file in persistent storage. Reject an unsupported file with an understandable response.
2. Add a worker that extracts text and produces embeddings. Store vectors in Qdrant. Indexing the same document twice should avoid duplicate records.
3. Retrieve passages, return a source reference and handle an empty result. Derive user scope from authenticated identity. Test that a second user cannot retrieve the first user's documents or cached answers.
4. Replace the API container and verify data survives. Stop the cache and check fallback behavior. Restore a backup into a separate environment and demonstrate rollback.

**Evidence for the README** • Include the architecture, setup from a clean checkout, sample request and response, measured image sizes, cold and warm build times, one debugging incident and the recovery procedure. Keep private data, real logs and credentials out of screenshots.

[Multi-stage builds](https://docs.docker.com/build/building/multi-stage/) · [Secrets](https://docs.docker.com/build/building/secrets/) · [GPU on Windows](https://docs.docker.com/desktop/features/gpu/) · [GitHub Actions](https://docs.docker.com/build/ci/github-actions/) · [Deployment](https://docs.docker.com/compose/how-tos/production/)

[Return to the course index](../README.md)
