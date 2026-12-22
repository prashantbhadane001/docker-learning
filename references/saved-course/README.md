# Docker for AI/ML Engineers

Build a small chat history API with FastAPI, PostgreSQL and Redis. Start with one Python process and finish by planning a release you can roll back.

**Learning path** • Lessons 01–13 consolidate the course. Lessons 14–18 extend the roadmap with new practice. The capstone connects the pieces.

## Start here

Use Docker Desktop in Linux container mode on Windows and open PowerShell. Run each command from the folder named in the exercise. If you already use Docker for work, check the active context before creating resources.

```powershell
docker context show
docker version
docker compose version
```

Look for both Client and Server. If only Client appears, start Docker Desktop and check the context again.

## How to use these notes

1. Predict what a command will change.
2. Run it and compare the result with the checkpoint.
3. Change one input. Explain the result before moving on.

**Three questions for every project**

- What goes into the image? Start with the Dockerfile.
- Which processes need to talk? Look at the Compose services and their network.
- Which files must survive replacement? Find the volumes and backups.

## Full lessons

[Read the entire book in one file](Docker-Course.md)

### Foundations and isolation

- [Lesson 01 · Why Docker exists](lessons/01.md)
- [Lesson 02 · Choose the right isolation](lessons/02.md)
- [Lesson 03 · Follow a Docker command](lessons/03.md)

### Images, builds and containers

- [Lesson 04 · Dockerfile, image and container](lessons/04.md)
- [Lesson 05 · Layers, build cache and versioning](lessons/05.md)
- [Lesson 06 · Manage a container through its lifecycle](lessons/06.md)

### Storage and networking

- [Lesson 07 · Decide where data lives](lessons/07.md)
- [Lesson 08 · Choose the address from the client's point of view](lessons/08.md)

### Compose and the chat API

- [Lesson 09 · Read Compose one service at a time](lessons/09.md)
- [Lesson 10 · Set configuration without changing code](lessons/10.md)
- [Lesson 11 · Build a chat history API](lessons/11.md)

### Debugging and Dockerfiles

- [Lesson 12 · Diagnose failures in order](lessons/12.md)
- [Lesson 13 · Write a Dockerfile from the startup command](lessons/13.md)

### Optimization, security and deployment

- [Lesson 14 · Reduce image size with a second build stage](lessons/14.md)
- [Lesson 15 · Protect credentials and limit permissions](lessons/15.md)
- [Lesson 16 · Package an ML workload](lessons/16.md)
- [Lesson 17 · Registry and continuous integration](lessons/17.md)
- [Lesson 18 · Deploy and roll back](lessons/18.md)
- [Capstone · Build an independent document assistant](lessons/19.md)

## Phase revision guides

[Phase 1 · Foundations and isolation](notes/01-foundations-and-isolation.md) · 01–03

[Phase 2 · Images, builds and containers](notes/02-images,-builds-and-containers.md) · 04–06

[Phase 3 · Storage and networking](notes/03-storage-and-networking.md) · 07–08

[Phase 4 · Compose and the chat API](notes/04-compose-and-the-chat-api.md) · 09–11

[Phase 5 · Debugging and Dockerfiles](notes/05-debugging-and-dockerfiles.md) · 12–13

[Phase 6 · Optimization, security and deployment](notes/06-optimization,-security-and-deployment.md) · 14–18 and capstone


For a first session, finish Lessons 01–03. If you already run containers, try the two build experiments in Lesson 05. For the complete application, open Phase 4.
## Run the chat lab

[Application code](labs/chat-api/app.py) · [Compose settings](labs/chat-api/compose.yaml) · [Lab instructions](labs/chat-api/README.md)

```mermaid
flowchart TD
    Client[PowerShell or browser] -->|localhost port 8000| API[FastAPI]
    API -->|look up history| Redis[Redis cache]
    API -->|cache miss or new message| DB[PostgreSQL]
    DB --> Volume[Named volume]
```

## Share on GitHub

Extract the ZIP and open the directory containing this README. Review the files, including the [CI workflow](.github/workflows/smoke.yml). The workflow runs on pushes and pull requests when Actions is enabled. Keep real .env files, credentials and personal datasets outside version control.

Create an empty repository on GitHub. In PowerShell, replace YOUR-USER and YOUR-REPO below. Check the staged list before committing.

```powershell
git init
git add README.md Docker-Course.md lessons notes labs .gitignore .github
git diff --cached --name-only
git commit -m "Add Docker course and FastAPI practice labs"
git branch -M main
git remote add origin https://github.com/YOUR-USER/YOUR-REPO.git
git push -u origin main
```
