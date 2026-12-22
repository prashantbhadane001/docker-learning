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

## Course map

1. **Foundations and isolation** · 01–03
2. **Images, builds and containers** · 04–06
3. **Storage and networking** · 07–08
4. **Compose and the chat API** · 09–11
5. **Debugging and Dockerfiles** · 12–13
6. **Optimization, security and deployment** · 14–18 and capstone

For a first session, finish Lessons 01–03. If you already run containers, try the two build experiments in Lesson 05. For the complete application, open Phase 4.

## How to navigate the full course

Open a phase and choose a lesson at the top. The shorter notes below those lesson links are for revision. Each lesson has a matching Markdown chapter. Commands assume Windows PowerShell and Linux containers. Run shell and SQL snippets only inside the indicated program. Use fresh practice directories and the named lab resources.

## Original 14-phase roadmap

The six reading sections group the original fourteen milestones. This cross-reference keeps the project sequence intact.

| Milestone | Where to study | What you should be able to do |
|---|---|---|
| 01 Fundamentals | 01–03 | Explain the kernel, engine and isolation |
| 02 Images and containers | 04–06 | Build, inspect and replace instances |
| 03 Dockerfiles | 04, 05, 13 | Write an image definition from a startup command |
| 04 Backend APIs | 08, 10, 11 | Publish FastAPI and configure Uvicorn |
| 05 Storage | 07 | Keep and restore database records |
| 06 Networks | 08 | Resolve service names and test TCP |
| 07 Compose | 09–10 | Read YAML, readiness and configuration |
| 08 Multi-service projects | 11 | Trace a request through FastAPI, Redis and PostgreSQL |
| 09 Debugging | 12 | Reproduce faults and verify a repair |
| 10 Optimization | 05, 14 | Compare build time, layer size and startup |
| 11 Security | 15 | Restrict permissions and deliver secrets |
| 12 AI workloads | 16 | Separate training, artifacts and inference |
| 13 Registry and CI | 17 | Build, test and identify a release |
| 14 Deployment | 18 and capstone | Plan recovery, monitoring and rollback |

### Suggested ten-week practice sequence

Allow 60–90 minutes on a practice day. Advance when you can reproduce the milestone without copying its solution.

1. Week 1 • Python isolation and architecture.
2. Week 2 • Images, commands and lifecycle.
3. Week 3 • Write a Dockerfile and run a Python API.
4. Week 4 • Replace a database container and connect services.
5. Week 5 • Rebuild the chat API from a blank Compose file.
6. Week 6 • Diagnose one deliberate fault per session.
7. Week 7 • Compare multi-stage builds and permissions.
8. Week 8 • Package a model and measure memory.
9. Week 9 • Rehearse CI, deployment and rollback.
10. Week 10 • Build the document assistant and record evidence.


# Phase 1 · Foundations and isolation

# Lesson 01 · Why Docker exists

**What problem does Docker solve?**

Your prediction API works on Windows with Python 3.11 and a model trained using scikit-learn 1.5.2. Your teammate has Python 3.12 and different package versions. A Linux server has no Python at all. Sending the source code leaves each person to reconstruct the environment.

A requirements file helps pip choose packages. The interpreter, operating system tools, external credentials, model weights and network services need their own plan. Docker lets you describe a consistent environment once, build it into an image and run the same image on compatible machines.

### Start with the workflow you already know

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app:app --reload
```

These are typical steps in an existing FastAPI project. For the Docker exercise below, there is no project to install. Docker supplies the interpreter.

### Why requirements.txt sometimes falls short

```python
import pytesseract
from PIL import Image

text = pytesseract.image_to_string(Image.open("document.png"))
print(text)
```

Installing Pillow and pytesseract allows imports. When the function launches the native program, a missing executable can produce TesseractNotFoundError. PDF rendering may likewise need Poppler, audio processing may need FFmpeg, and file identification can need libmagic.

```mermaid
flowchart TD
    A[Python OCR application] --> B[pytesseract wrapper]
    B --> C[Tesseract executable]
    C --> D[Language files]
    C --> E[System libraries]
```


A teammate installs your OCR project's Python dependencies. The import succeeds, but reading a scanned invoice fails. The Python wrapper expects the Tesseract executable and language files on the machine. A requirements file alone cannot supply those system tools.

A Docker image can package the Python interpreter, the wrapper, system tools and code together. A container runs a process from that image. External services, input files and compatible hardware still matter.

### Try two Python runtimes

```powershell
python --version
docker run --name d01-py311 python:3.11-slim python --version
docker run --name d01-py312 python:3.12-slim python --version
docker ps -a --filter "name=d01-"
python --version
```

The first Python command uses your laptop's interpreter. Skip both local checks if Python is unavailable. Docker pulls missing images, starts each interpreter and prints its version. The local Python version stays the same.

**Read the command** • In `docker run [options] IMAGE [command]`, options before the image tell Docker what to do. Words after the image specify the program and its arguments.

**Checkpoint** • Both containers should show Exited (0). Python completed its task. A batch scoring job can end the same way. A web server normally stays alive to accept requests.

```powershell
docker rm d01-py311 d01-py312
```


### Read a command from left to right

```powershell
docker run --rm python:3.10-slim python --version
docker run --rm python:3.11-slim python -c "print(100 + 200)"
docker image ls python
```

| Part | Purpose |
|---|---|
| docker | Ask the selected Docker engine to do something |
| run | Create and start a container |
| --rm | Remove that container after it exits |
| python:3.11-slim | Choose the Python repository and image tag |
| python -c | Ask the interpreter inside the container to execute code |
| print(100 + 200) | Print 300 and finish |

### Choose the correct expectation

A prediction script exits once it has produced a result. A worker waits for more queue messages. A training process can run for hours and still exit successfully. A server that disappears during startup needs investigation. The same Exited state has different meanings for each workload.

**What Docker can and cannot guarantee** • Packaging reduces dependency conflicts, simplifies onboarding and makes releases repeatable. The host must still provide compatible hardware, sufficient RAM and working networking. Containerization alone cannot fix model accuracy, broken credentials, GPU driver compatibility or data loss.

### Troubleshooting your first run

1. PowerShell cannot find Docker. Try `Get-Command docker`. Reopen PowerShell after installation.
2. Client works but Server fails. Check Docker Desktop, `docker context ls` and `wsl --status`.
3. Unable to find image locally. Wait for the pull to complete. If it fails, read the final registry or network error.

### Independent practice and answer key

Run Python 3.12, calculate 300 in Python 3.11, list downloaded images and explain why a temporary container disappears. Try writing the commands before checking below.

```powershell
docker run --rm python:3.12-slim python --version
docker run --rm python:3.11-slim python -c "print(100 + 200)"
docker images
docker ps
docker ps -a
```

**Explain it aloud** • I package my application and the dependencies it needs into an image. Docker starts a container from that image. The main process determines how long it runs. A temporary container is removed when its command ends, while the image remains available.

---

# Lesson 02 · Choose the right isolation

### What sits underneath Python?

When NumPy allocates an array with 10,000 rows and 10,000 columns of 64-bit floats, the values alone require 800 million bytes. The memory allocator and operating system manage the memory that backs those values. The kernel also schedules processes, handles files and controls access to devices.

```mermaid
flowchart TD
    A[Python application] --> B[Python and native libraries]
    B --> C[Operating system kernel]
    C --> D[CPU]
    C --> E[Memory]
    C --> F[Storage and devices]
```

### Explore venv from Windows

In a fresh folder, compare the interpreter before and after activation.

```powershell
python -c "import sys, platform; print(sys.executable, platform.system())"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -c "import sys, platform; print(sys.executable, platform.system())"
python -m pip --version
deactivate
docker run --rm python:3.11-slim python -c "import sys, platform; print(sys.executable, platform.system())"
```

Activation changes PATH so this shell finds the project's Python first. Windows stays Windows. In a Linux container the result generally includes /usr/local/bin/python and Linux. If activation is restricted, call `.\.venv\Scripts\python.exe` directly.

| Item in .venv | Purpose |
|---|---|
| Scripts | Executables and activation scripts |
| Lib/site-packages | Project-specific Python packages |
| pyvenv.cfg | Information about the Python installation |

Never copy a Windows .venv into a Linux image. Executable formats, paths and compiled extensions can differ. Reinstall from a dependency file inside the image.

### How a VM changes the picture

A hypervisor allocates virtual CPUs, memory, disks and network interfaces to each virtual machine. A Type 1 hypervisor such as Hyper-V runs directly above hardware. A hosted system such as VirtualBox is commonly described as Type 2. A cloud VM can itself host Docker.

```mermaid
flowchart TD
    A[Windows laptop] --> B[Docker Desktop with WSL 2]
    B --> C[Linux kernel]
    C --> D[FastAPI container]
    C --> E[Redis container]
    C --> F[PostgreSQL container]
```


- **Python venv** gives one project its own installed Python packages. Use it for experiments on a machine with the right interpreter and system libraries.
- **Container** gives an application its own filesystem view, processes and network settings. Use it to package an API with its system dependencies.
- **Virtual machine** boots a guest OS with its own kernel. Use it when you need a different kernel or a separate operating system.

On Windows, Docker Desktop commonly runs Linux containers through WSL 2. Those containers share a Linux kernel. Namespaces control which processes, mounts and network interfaces a container sees. Control groups, or cgroups, account for resources and enforce limits such as memory.

### Compare two distributions

```powershell
docker run --rm alpine:3.21 cat /etc/os-release
docker run --rm python:3.11-slim cat /etc/os-release
docker run --rm alpine:3.21 uname -r
docker run --rm python:3.11-slim uname -r
```

Expect different distribution information and the same kernel release on the same local Linux engine. `--rm` removes each temporary container after its command finishes.

**Try it yourself** • Which tool would you choose for two projects needing different NumPy versions? A venv per project can handle this. Add an OS dependency like Poppler and an image becomes useful for sharing the full setup.


### Compare the boundaries

| Property | venv | Linux container | VM |
|---|---|---|---|
| Python packages | Per environment | Per image and container | Per guest setup |
| System tools | Shared host | Packaged user space | Guest OS |
| Kernel | Host | Shared Linux kernel | Guest kernel |
| Process and network view | Host | Usually isolated | Guest |
| Resource limits | No built-in controls | Configurable | VM settings |
| Best fit | Local Python experiments | Reproducible service | Separate OS requirements |

### Two kernel features in practice

Namespaces give the process its own view of resources such as hostnames, process IDs and network interfaces. Cgroups track usage and can cap it. This command sets an upper bound equivalent to one CPU and 512 MiB of memory.

```powershell
docker run --rm --memory=512m --cpus=1 python:3.11-slim python -c "import platform; print(platform.system(), platform.python_version(), platform.release(), platform.machine())"
```

### Prove isolation with a package

```powershell
docker run --rm -it python:3.11-slim sh
```

Inside the shell run the following.

```sh
python -m pip install requests
python -c "import requests; print(requests.__version__)"
exit
```

Back in PowerShell, start a new instance.

```powershell
docker run --rm python:3.11-slim python -c "import requests"
```

On a clean base image without requests this raises ModuleNotFoundError. The previous container was removed along with its installed files. To share the installation, build a new image.

**Scenario practice** • For RAG development you can run FastAPI in a local venv and PostgreSQL in Docker. In that arrangement the API uses a published host port. Move both into Compose and the API uses the database service name. To test different kernel versions, choose VMs.

**Interview answer** • A venv separates Python installations and packages for a project. Containers package user-space dependencies and isolate processes while sharing a kernel. A VM boots its own kernel. I choose the smallest boundary that covers the dependencies I need to reproduce.

---

# Lesson 03 · Follow a Docker command

### Trace one request

```mermaid
sequenceDiagram
    participant C as Docker CLI
    participant D as Docker daemon
    participant R as Registry
    participant T as Runtime
    C->>D: Request a new container
    opt Image missing
        D->>R: Fetch missing image content
        R-->>D: Manifest and layers
    end
    D->>D: Prepare filesystem and network
    D->>T: Start the configured process
    T-->>D: Report task status
    D-->>C: Return container information
```

### Client, server and API

When you enter `docker ps`, the CLI asks the daemon for container data and formats its answer. A running application can continue when the CLI exits. Docker Desktop bundles a development environment and dashboard. A Linux server can run the engine as a background service.

| CLI action | Simplified Engine API operation |
|---|---|
| docker ps | GET /containers/json |
| docker ps -a | GET /containers/json?all=1 |
| docker images | GET /images/json |
| docker create | POST /containers/create |
| docker start | POST /containers/{id}/start |
| docker stop | POST /containers/{id}/stop |
| docker logs | GET /containers/{id}/logs |
| docker rm | DELETE /containers/{id} |
| docker info | GET /info |

Actual requests include version prefixes and parameters. Linux commonly uses a Unix socket and Windows can use a named pipe. A context selects the endpoint, which may be remote. Access to the daemon is powerful. Keep its socket out of untrusted containers.

The Python Docker SDK can make the same kinds of requests. With the docker Python package installed on a trusted developer machine, this lists running containers.

```python
import docker
client = docker.from_env()
for container in client.containers.list():
    print(container.name, container.status)
```

### Why pulling is faster the second time

The full reference `docker.io/library/python:3.11-slim` names the registry, namespace, repository and tag. Docker Hub is the default for this short name. Other registries include GHCR, ECR, Artifact Registry, Azure Container Registry and Harbor. Under the normal missing-image policy, the local store can satisfy the next run.

### Inspect the engine

```powershell
docker context ls
docker context show
docker version
docker info --format '{{.DefaultRuntime}}'
docker info --format '{{.KernelVersion}}'
docker info --format '{{.NCPU}}'
docker info --format '{{.OperatingSystem}}'
```

The CLI may report Windows while the server reports Linux. A typical runtime chain is dockerd, containerd, shim and runc. OCI defines common runtime conventions. The shim keeps track of the running process and its exit status after runc finishes launching it.


PowerShell launches the Docker CLI. The CLI sends API requests to the engine selected by the active context. The daemon coordinates images, networks and volumes. In a typical Linux setup, containerd manages execution, a shim supervises the process and runc sets up the isolated process through the kernel.

### Follow a real server

```powershell
docker run -d --name d03-web -p 127.0.0.1:8083:8000 python:3.11-slim python -m http.server 8000 --directory /tmp
docker port d03-web
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8083/
docker logs d03-web
docker top d03-web
```

Wait for the server to start before requesting the page. The browser reaches host port 8083. Docker forwards traffic to port 8000 inside the container. Look for the GET request and status 200 in the logs. The server keeps running after PowerShell returns because `-d` starts it in the background.

**If it fails** • `docker --version` only checks the CLI. Use `docker version` to check the server connection too. If the port is taken, change 8083 on the host side and use that port in the URL.

```powershell
docker stop d03-web
docker rm d03-web
```

**Phase checkpoint** • Explain why closing a terminal leaves the detached server running while a version check finishes immediately.

[Docker Engine](https://docs.docker.com/engine/) · [Run containers](https://docs.docker.com/engine/containers/run/)


### Repeat the server lab and inspect it while running

```powershell
docker run -d --name d03-inspect -p 127.0.0.1:8084:8000 python:3.11-slim python -m http.server 8000 --directory /tmp
docker inspect --format '{{.State.Status}}' d03-inspect
docker inspect --format '{{.State.Pid}}' d03-inspect
docker inspect --format '{{.Config.Image}}' d03-inspect
docker inspect --format '{{json .Config.Cmd}}' d03-inspect
docker exec d03-inspect python -c "print(open('/proc/1/cmdline','rb').read().split(b'\x00'))"
docker stats --no-stream d03-inspect
docker exec -it d03-inspect sh
```

Inside the shell, run `pwd`, `ls`, `cat /etc/os-release`, `uname -r` and `exit`. The server remains alive because exec created an additional shell. The Python process has PID 1 inside the container and can have a different PID on the Linux host.

```powershell
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8084/
docker logs --tail=5 d03-inspect
docker stop d03-inspect
docker rm d03-inspect
```

### Independent challenge

Run ml-api on host port 9000 with Python 3.11 and rag-api on 9001 with Python 3.12. Both should listen on 8000 internally. Stop one, request the other, then start the first without creating a replacement.

```powershell
docker run -d --name ml-api -p 127.0.0.1:9000:8000 python:3.11-slim python -m http.server 8000 --directory /tmp
docker run -d --name rag-api -p 127.0.0.1:9001:8000 python:3.12-slim python -m http.server 8000 --directory /tmp
docker stop ml-api
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:9001/
docker start ml-api
docker stop ml-api rag-api
docker rm ml-api rag-api
```

**Checkpoint** • Two different network namespaces allow both processes to listen on 8000. Distinct host ports give the browser a separate path to each one.

---


# Phase 2 · Images, builds and containers

# Lesson 04 · Dockerfile, image and container

### Start with the exact four-line build

Use a separate folder called first-image. You need two files. Here the score is fixed, so you can tell which code ran by reading the output.

**app.py**

```python
import platform
import socket

def predict(score):
    if score >= 0.7:
        return "High Confidence"
    return "Low Confidence"

score = 0.85
print("ML Prediction Application")
print("Application Version: 1.0")
print("Python Version:", platform.python_version())
print("Operating System:", platform.system())
print("Hostname:", socket.gethostname())
print("Prediction Score:", score)
print("Prediction Result:", predict(score))
```

**Dockerfile**

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY app.py .
CMD ["python", "app.py"]
```

FROM supplies the interpreter. WORKDIR sets the current directory and creates it if needed. COPY adds a snapshot of the file. CMD stores a default command to use at startup. The build itself does not execute the prediction.

```powershell
Get-ChildItem
docker build -t ml-predictor:v1 .
docker image ls ml-predictor
docker run --name predictor-1 ml-predictor:v1
docker run --name predictor-2 ml-predictor:v1
docker run --name predictor-3 ml-predictor:v1
docker ps -a --filter "name=predictor-"
docker inspect --format '{{.Id}} {{.Image}}' predictor-1 predictor-2 predictor-3
```

Expect three container IDs, one common image ID and three successful exits. The relationship is similar to creating several Python objects from one class. Each object has its own state. Containers also have isolated filesystem and process views.

```mermaid
flowchart TD
    A[Dockerfile and app.py] -->|build| B[Image v1]
    B --> C[Predictor 1]
    B --> D[Predictor 2]
    B --> E[Predictor 3]
```

### Edit, restart and rebuild

Change the threshold to 0.9 and the version label to 2.0. Save the file. Before running the next block, write down the result you expect for each container.

```powershell
docker start -a predictor-1
docker run --name predictor-4 ml-predictor:v1
docker build -t ml-predictor:v2 .
docker run --name predictor-5 ml-predictor:v2
docker start -a predictor-1
docker run --rm ml-predictor:v2 cat app.py
docker run --rm ml-predictor:v2 ls -la
docker run --rm ml-predictor:v2 python --version
```

The sequence is high, high, low, high. The new v1 container still starts from the old snapshot. The v2 container alone uses the changed threshold. The last three commands replace CMD to inspect the same image.

| Change | Action |
|---|---|
| Temporary stop | Start the existing container |
| Process needs a fresh start | Restart |
| Source copied during build | Rebuild and recreate |
| Port, mount or environment changed | Recreate with new settings |
| Image updated in registry | Pull the intended release and recreate |
| Bind-mounted Python edited | Reload the process if required |

If Docker cannot find the Dockerfile, use `Get-Location` and `Get-ChildItem` to check the extension. For Dockerfile.dev, use `docker build -f Dockerfile.dev -t ml-predictor:dev .`. If the source lives under src, use `COPY src/app.py .`.

```powershell
docker rm predictor-1 predictor-2 predictor-3 predictor-4 predictor-5
```

### Continue with a dependency-based predictor

Switch to a new predictor directory. The repository supplies these files in labs/predictor. Keep the first version of this example available for Lesson 06.


A Dockerfile describes the build. The resulting image stores files and startup settings. A container adds its own writable layer and execution state. Several containers can use one image.

### Create the three project files

**requirements.txt**

```text
numpy==1.26.4
```

**app.py** • This is a threshold calculation for practice, without a trained model.

```python
import numpy as np

score = np.mean([0.85, 0.92, 0.78, 0.95])
threshold = 0.80
print(round(score, 3), "high" if score >= threshold else "low")
```

**Dockerfile** • Save without a .txt extension.

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
CMD ["python", "app.py"]
```

```powershell
docker build --progress=plain -t d04-predict:v1 .
docker run --name d04-first d04-predict:v1
docker run --rm d04-predict:v1 pwd
```

Expect `0.875 high` and then `/app`. The dot at the end of the build command selects your local folder as the build context. The dot after `COPY app.py` means the image's current directory, `/app`. The last command replaces the default Python command with `pwd`.

### Prove which code runs

Change the threshold to 0.90 and save. Predict the two results before running these commands.

```powershell
docker start -a d04-first
docker build --progress=plain -t d04-predict:v2 .
docker run --rm d04-predict:v2
```

The existing container still prints high. The new image prints low. COPY captured the source during the build. A restart cannot import a local edit.


### Independent assignment · Customer churn

Create predict.py using customer Rahul, monthly usage 15 and five support complaints. Assign high risk when usage is below 20 and complaints exceed three. Otherwise assign medium risk below 40, then low risk. Print name, risk, Python version and hostname. Build with Python 3.12 Slim and WORKDIR /application. Tag the image churn-predictor:v1.

Create churn-1 and churn-2. Compare IDs. Change usage to 60, build v2 and compare the new result with `docker start -a churn-1`. The original should remain high and the replacement should show low. This is a rules exercise, without a trained classifier.

**Interview answer** • The Dockerfile records build instructions. The image preserves files and startup defaults. A container uses those defaults and adds an independent writable layer and process state.

---

# Lesson 05 · Layers, build cache and versioning

### Why one prompt edit can trigger a large download

A RAG backend often has PyTorch, transformers and sentence-transformers. Editing a prompt should rarely affect a package install. Look at which files Docker has already copied at the moment pip runs.

**Slow ordering for code edits**

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
CMD ["python", "app.py"]
```

**Cache-friendly ordering**

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

In the first version an edited prompt changes the previous filesystem snapshot. In the second version pip sees only the dependency file and base environment. A cache hit reuses a matching result. A miss requires new work. A timestamp-only edit usually does not invalidate COPY. A different builder may have an empty cache.

### Layers and disk usage

Suppose a common base occupies 150 MB and three projects add 300, 500 and 250 MB. The images total 1,500 MB if you sum their apparent sizes. With the base stored once the example uses 1,200 MB. Actual storage depends on compression, deduplication and build cache. Loaded models in separate processes may still consume memory independently.

COPY and RUN can add filesystem changes. CMD, ENTRYPOINT, ENV and EXPOSE store configuration. When an application changes an existing image file, copy-on-write storage keeps the original lower layer intact and writes the modification in the container's upper layer.

```mermaid
flowchart TD
    A[Change application code] --> B[Reuse dependency copy]
    B --> C[Reuse installation]
    C --> D[Copy updated application]
    E[Change requirements] --> F[Re-evaluate installation]
    F --> D
```


Image layers store filesystem changes. Containers share those read-only layers. The build cache lets the builder reuse results when inputs are unchanged. Look for `CACHED` next to pip during the v2 build.

### Experiment A · Change only the code

Change 0.90 to 0.91 and rebuild. With the same builder and a warm cache, pip should be skipped. Moving `COPY . .` above pip makes even a prompt edit part of the installation step's inputs.

### Experiment B · Change dependencies

Add `requests` on a new line in requirements.txt and rebuild. Look for pip running again. Docker's cache can skip the installation step entirely. The pip option `--no-cache-dir` controls pip's own download cache.

```powershell
docker build --progress=plain -t d04-predict:v3 .
docker history d04-predict:v3
docker system df -v
docker tag d04-predict:v3 d04-predict:practice
docker image ls d04-predict
docker image inspect python:3.11-slim --format '{{json .RepoDigests}}'
```

A tag is a readable name that can move. The two tags v3 and practice should share an image ID. A registry digest identifies a specific manifest or image index. Record it for reproducible releases. The tag `latest` carries no guarantee of freshness.

**Choosing a rebuild** • Use `--pull` to check for an updated base. Use `--no-cache` to bypass normal build cache reuse during diagnosis. A .dockerignore file can exclude .env, .venv, .git, local datasets and logs. Deleting a file in a later layer can leave its bytes in an earlier one.


### Reproduce the slow and fast builds

Copy the predictor folder into a scratch folder. Save the two Dockerfiles above as Dockerfile.slow and Dockerfile.fast. Build both, edit only the threshold and repeat both build commands. Compare the pip line.

```powershell
docker build --progress=plain -f Dockerfile.slow -t cache-demo:slow .
docker build --progress=plain -f Dockerfile.fast -t cache-demo:fast .
docker history --no-trunc cache-demo:fast
docker image inspect cache-demo:fast --format '{{json .RootFS.Layers}}'
docker buildx du
```

Record the cold build, unchanged repeat, source edit and requirements edit. In the last case modify actual file contents. Changing CMD alone should leave installation reusable. Changing the base Python version normally invalidates dependent steps.

### Separate the package cache from the build cache

```dockerfile
# syntax=docker/dockerfile:1
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN --mount=type=cache,target=/root/.cache/pip pip install -r requirements.txt
COPY app.py .
CMD ["python", "app.py"]
```

A Docker cache hit skips pip entirely. A BuildKit cache mount lets pip reuse downloads when installation must run again. Keep pip caching enabled when using this mount.

### Keep the build context small

```text
.venv/
venv/
__pycache__/
*.pyc
.git/
.env
.env.*
*.pem
*.key
.vscode/
.idea/
logs/
*.log
.pytest_cache/
.ipynb_checkpoints/
uploads/
```

Place those patterns in .dockerignore. Git has its own .gitignore. Exclude models and datasets only when the runtime receives them another way. Copying a 2 GB training file in one layer and deleting it in the next still leaves the earlier bytes in the image.

### Identity and reproducibility

```powershell
docker pull python:3.11-slim
docker images --digests
docker image inspect python:3.11-slim --format '{{.Id}}'
docker image inspect python:3.11-slim --format '{{json .RepoDigests}}'
docker build --pull --no-cache -t cache-demo:fresh .
```

The image ID identifies local image configuration. A published digest can identify a registry manifest or a multi-platform index. They often differ. A local build may have no repository digest. A tag can move to a new image and existing containers still reference their original image.

**Challenge** • Take a Python RAG service with a 3 GB venv and 5 GB local model. Separate dependencies from source, decide where the model belongs and check whether a prompt edit triggers pip. Record the evidence from the build log.

---

# Lesson 06 · Manage a container through its lifecycle

### Pick a command by the current state

```mermaid
stateDiagram-v2
    [*] --> Created: create
    Created --> Running: start
    Running --> Paused: pause
    Paused --> Running: unpause
    Running --> Exited: finish or stop
    Exited --> Running: start
    Exited --> [*]: remove
```

A container can also show Restarting while a restart policy retries a failed process. Inspect its logs before increasing the retry count.

### Web server lifecycle lab

```powershell
docker create --name lesson-server -p 127.0.0.1:8080:8000 python:3.11-slim python -m http.server 8000 --directory /tmp
docker ps -a --filter "name=lesson-server"
docker start lesson-server
docker run -d --name quick-server -p 127.0.0.1:8081:8000 python:3.11-slim python -m http.server 8000 --directory /tmp
docker port lesson-server
docker exec -it lesson-server sh
```

In the shell, run `pwd` and `exit`. Open both browser ports. The first server remains available because only your extra shell exited. Use `docker logs -f lesson-server` to watch requests. Ctrl+C ends log following. Attaching to the main process instead can forward an interrupt to the application.

```powershell
docker pause lesson-server
docker ps
docker unpause lesson-server
docker stop --timeout 5 lesson-server
docker inspect --format '{{.State.ExitCode}}' lesson-server
docker start lesson-server
docker restart lesson-server
docker stop lesson-server quick-server
docker rm lesson-server quick-server
```

During pause, requests can stall because processes are frozen. Stop sends the configured stop signal and waits for shutdown. After the timeout Docker can force termination. Use `docker kill` only when you intend immediate termination.


```powershell
docker create --name d06-worker python:3.11-slim python -u -c "import time; print('ready'); time.sleep(600)"
docker start d06-worker
docker logs d06-worker
docker exec d06-worker sh -c 'echo saved > /tmp/result'
docker pause d06-worker
docker unpause d06-worker
docker restart d06-worker
docker exec d06-worker cat /tmp/result
docker stats --no-stream d06-worker
```

**Observe** • The file still says saved. Restarting starts a fresh process in the same container. Pausing freezes the existing process. Removing the container discards its writable layer.

- `run` creates and starts. `start` reuses an existing container.
- `exec` launches a second process. `attach` connects to the main process streams, so an interrupt may affect the application.
- `stop` requests shutdown and waits before forcing it. `kill` sends SIGKILL by default. A worker writing results needs a chance to finish.
- `logs -f` follows output. Ctrl+C stops following.

```powershell
docker stop d06-worker
docker cp d06-worker:/tmp/result ./result.txt
docker rm d06-worker d04-first
```

**Checkpoint** • Read result.txt locally. Which copy survives removal? Only the exported file. Next, give the container a storage location that survives automatically.

[Build cache](https://docs.docker.com/build/cache/optimize/) · [Container commands](https://docs.docker.com/reference/cli/docker/container/)


### Exit codes through a controlled failure

```powershell
docker run --name d06-fail python:3.11-slim python -c "raise RuntimeError('missing model')"
docker logs d06-fail
docker inspect --format '{{json .State}}' d06-fail
docker rm d06-fail
```

Expect the traceback and exit 1. For a failed docker run, 125 commonly indicates a Docker invocation error, 126 an executable that cannot run and 127 a command that cannot be found. A successful one-shot job often exits 0. See Lesson 12 for signals and OOM diagnosis.

**Independent exercise** • Run practice-api at 127.0.0.1:8083. Record its ID. Pause, unpause, stop and start. Check the ID again, then remove the container and confirm its image remains. A stopped container reserves its name until removed.

---


# Phase 3 · Storage and networking

# Lesson 07 · Decide where data lives

### Predict the outcome before removing anything

Imagine a document worker saves three files. A temporary conversion goes under /tmp, a model cache goes into a named volume and an extracted Markdown file goes into a bind-mounted Windows directory. Which should survive replacement? Check the actual mount behind each directory.

| Storage | Stop and start | Remove container | Who chooses the location? |
|---|---|---|---|
| Ordinary writable layer | Kept | Lost | Docker |
| Named volume | Kept | Kept until deleted | Docker |
| Bind mount | Kept | Host files remain | You |
| tmpfs | Cleared | Cleared | Memory-backed mount |

On Docker Desktop, Linux volumes live inside Docker's Linux environment. Use Docker commands to inspect and manage them. Do not edit the database's raw files in the VM.

### A clean experiment without an image-declared volume

```powershell
docker run --name d07-file alpine:3.21 sh -c 'echo prediction > /tmp/score'
docker cp d07-file:/tmp/score ./score-copy.txt
docker rm d07-file
docker run --rm alpine:3.21 cat /tmp/score
Get-Content ./score-copy.txt
```

The new container reports no such file. The exported copy still says prediction. This experiment isolates the writable layer without PostgreSQL's automatic data volume.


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


### Anonymous volume experiment

```powershell
docker run --name d07-anon -v /data alpine:3.21 sh -c 'echo hello > /data/item'
$volumeName = docker inspect d07-anon --format '{{(index .Mounts 0).Name}}'
docker rm d07-anon
docker run --rm --mount "type=volume,source=$volumeName,target=/data,readonly" alpine:3.21 cat /data/item
```

The generated volume still holds hello. A later container needs the original name to reconnect. Confirm the name using `docker volume inspect $volumeName`. To remove only this disposable volume, run `docker volume rm $volumeName` after verifying its identity.

### Temporary memory-backed storage

```powershell
docker run -d --name d07-temp --tmpfs /scratch:rw,size=16m alpine:3.21 sleep 600
docker exec d07-temp sh -c 'echo page1 > /scratch/page'
docker restart d07-temp
docker exec d07-temp ls -la /scratch
docker stop d07-temp
docker rm d07-temp
```

The directory is empty after restart. Use tmpfs when the program can recreate its temporary intermediate files. Account for RAM use when rendering large PDF pages.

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

---

# Lesson 08 · Choose the address from the client's point of view

### Start with the client

A port identifies a listening service. An IP address identifies a network interface. DNS translates a name to an address. Inside the API container, localhost reaches only the API's network namespace. The name redis points to the Redis service on the same user-defined network.

```mermaid
flowchart LR
    A[Windows browser] -->|127.0.0.1 port 8000| B[FastAPI]
    B -->|redis port 6379| C[Redis]
```

The built-in default bridge has limited automatic name discovery. A user-defined bridge supplies DNS for named containers. Publishing one API port lets a browser enter the network. Redis needs no published host port for this example.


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


### Full project · FastAPI calls Redis

Use an empty network-api folder. These same files are in labs/network-api. Start with the code and Dockerfile. Lesson 09 will replace the manual startup commands with Compose.

**requirements.txt**

```text
fastapi
uvicorn
redis
```

**app.py**

```python
import os
import redis
from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()
host = os.getenv("REDIS_HOST", "redis")
port = int(os.getenv("REDIS_PORT", "6379"))
client = redis.Redis(host=host, port=port, socket_connect_timeout=2,
                     socket_timeout=2, decode_responses=True)

@app.get("/")
def home():
    return {"message": "FastAPI is running", "redis_host": host, "redis_port": port}

@app.get("/health")
def health():
    try:
        client.ping()
        return {"api": "ok", "redis": "ok"}
    except redis.RedisError:
        return JSONResponse(status_code=503, content={"api": "ok", "redis": "unavailable"})
```

**Dockerfile**

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Build and start by hand

```powershell
docker build -t network-practice-api:1.0 .
docker network create ai-practice-network
docker run -d --name d08-redis --network ai-practice-network --network-alias redis redis:7-alpine
docker run -d --name d08-api --network ai-practice-network -p 127.0.0.1:8000:8000 -e REDIS_HOST=redis network-practice-api:1.0
docker network inspect ai-practice-network
docker port d08-api
docker logs d08-api
```

After Uvicorn starts, run the following.

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
docker exec d08-api python -c "import socket; print(socket.gethostbyname('redis'))"
docker stop d08-redis
Invoke-RestMethod http://127.0.0.1:8000/health
docker start d08-redis
```

Expect both services to say ok at first. The second request deliberately produces HTTP 503, which PowerShell reports as an error. The root URL still works. Retry health after Redis is ready.

### Diagnose a broken network

```powershell
docker network disconnect ai-practice-network d08-api
docker inspect d08-api --format '{{json .NetworkSettings.Networks}}'
docker network connect ai-practice-network d08-api
docker exec d08-api python -c "import redis; print(redis.Redis(host='redis').ping())"
```

The final command should print True. If the browser still fails, inspect the port mapping separately. A DNS failure points to network membership or a misspelled name. A refused connection points to the listening process or port.

```powershell
docker stop d08-api d08-redis
docker rm d08-api d08-redis
docker network rm ai-practice-network
```

**Exercise** • Publish the API on 8090. Keep Uvicorn on 8000 and Redis on 6379. Which value changes in Python? None. Only the host side of the port mapping changes.

---


# Phase 4 · Compose and the chat API

# Lesson 09 · Read Compose one service at a time

### First understand Compose in four sentences

FastAPI handles requests. Redis remembers recent results. Each runs in a separate container. A Compose file records how to start both and how they find each other.

Use the network-api folder from Lesson 08. Its app.py, requirements.txt and Dockerfile already define the API. Make sure the manual containers from Lesson 08 are stopped.

### Start with the smallest working file

```yaml
services:
  api:
    build: .
    ports:
      - "127.0.0.1:8000:8000"
    environment:
      REDIS_HOST: redis
  redis:
    image: redis:7-alpine
```

Read indentation as ownership. The api and redis keys line up, so they describe two separate services. The ports list is indented under api. It publishes one API port. Redis uses an existing image. The service name redis becomes its hostname.

```powershell
docker compose version
docker compose config --quiet
docker compose up --build -d
docker compose ps -a
docker compose logs --tail=30 api
Invoke-RestMethod http://127.0.0.1:8000/health
```

Wait for both programs before the request. If the API starts first you may briefly see 503. This explains why readiness matters.

### Add a readiness check

Replace the entire two-service file with the following version. The repository copy already contains this version.

```yaml
services:
  api:
    build: .
    ports:
      - "127.0.0.1:8000:8000"
    environment:
      REDIS_HOST: redis
      REDIS_PORT: "6379"
    depends_on:
      redis:
        condition: service_healthy
  redis:
    image: redis:7-alpine
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 5
      start_period: 5s
```

```powershell
docker compose up -d
docker compose exec api printenv REDIS_HOST
docker compose exec redis redis-cli ping
docker network ls
docker compose logs -f api
```

Expect redis and PONG. End log following with Ctrl+C. The default network is usually named after the folder with _default appended. Use `docker network inspect` with the name you actually see.

| Need | Command |
|---|---|
| Start in foreground and see logs | docker compose up |
| Start detached | docker compose up -d |
| Rebuild copied source | docker compose up --build -d |
| Enter the API | docker compose exec api sh |
| Stop but keep containers | docker compose stop |
| Start those containers | docker compose start |
| Restart one existing process | docker compose restart api |
| Remove containers and project network | docker compose down |

Stop the two-service lab with `docker compose down` before moving to the next folder.

### Extend the design to three services

Create a separate chat-api folder. The following Compose file belongs with Lesson 11's Python code. Save it now, then configure the environment in Lesson 10.


The Dockerfile builds the Python image. Compose describes which containers to run together. The project network gives each service a hostname matching its YAML key.

Start with this mental translation of the commands you already know.

- `docker build .` becomes `build: .` under api.
- `docker run redis:7-alpine` becomes `image: redis:7-alpine` under redis.
- `-p` becomes ports. Only the API needs a browser connection.
- `-e` becomes environment. Each service gets the values it needs.
- `-v` becomes volumes. The db service mounts the project volume.
- `--network` is optional here. Compose connects the services automatically.

### compose.yaml

In a folder called chat-api, save the files in this phase together. The GitHub version includes these files in labs/chat-api.

```yaml
services:
  api:
    build: .
    ports:
      - "127.0.0.1:${APP_PORT:-8000}:8000"
    environment:
      PGHOST: db
      PGUSER: chat
      PGDATABASE: chat
      PGPASSWORD: ${DB_PASSWORD:?Set DB_PASSWORD in .env}
      REDIS_HOST: redis
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_healthy

  db:
    image: postgres:17
    environment:
      POSTGRES_USER: chat
      POSTGRES_DB: chat
      POSTGRES_PASSWORD: ${DB_PASSWORD:?Set DB_PASSWORD in .env}
    volumes:
      - records:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "chat", "-d", "chat"]
      interval: 3s
      timeout: 3s
      retries: 15

  redis:
    image: redis:7-alpine
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 3s
      timeout: 2s
      retries: 10

volumes:
  records:
```

**Read it from the bottom** • records declares storage. db mounts it. Redis answers PING. The API starts once both readiness checks pass. Startup checks do not guarantee that a dependency stays available.


### Read the health checks

Interval controls the time between probes. Timeout limits one probe. Retries counts consecutive failures before Docker marks a running container unhealthy. A start period gives the application time to initialize. A simple list under depends_on controls startup order. The service_healthy condition adds a readiness requirement.

**Exercise** • Stop Redis while the two-service API runs. Which URL still responds normally? The root endpoint. Health checks influence initial startup and status. An API still needs to handle a later outage.

---

# Lesson 10 · Set configuration without changing code

### Why configuration matters

A retrieval API uses top_k to decide how many passages to retrieve. Change that value in code copied into an image and you have to rebuild. Read it from an environment variable and you can reuse the image.

### Build a standalone configuration lab

Use a new directory, labs/env-api in the repository. No Redis or database is needed.

**.env**

```text
APP_NAME=AI Assistant
MODEL_NAME=llama
TOP_K=5
APP_PORT=8000
```

**app.py**

```python
import os
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "application": os.getenv("APP_NAME"),
        "model": os.getenv("MODEL_NAME"),
        "top_k": int(os.getenv("TOP_K", "5"))
    }
```

**requirements.txt**

```text
fastapi
uvicorn
```

**Dockerfile**

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

**compose.yaml**

```yaml
services:
  api:
    build: .
    ports:
      - "127.0.0.1:${APP_PORT}:8000"
    environment:
      APP_NAME: ${APP_NAME}
      MODEL_NAME: ${MODEL_NAME}
      TOP_K: ${TOP_K}
```

If using the repository, copy the provided sample to .env on first use with `Copy-Item .env.example .env`. In the new directory, run the following commands.

```powershell
docker compose config
docker compose up --build -d
docker compose exec api printenv MODEL_NAME
Invoke-RestMethod http://127.0.0.1:8000/
```

Wait for startup. Expect AI Assistant, llama and 5. Python receives strings. The int conversion gives top_k its numeric type. A missing value uses the fallback, while an invalid string such as five raises an error.

### Change the configuration

```text
APP_NAME=Advanced AI Assistant
MODEL_NAME=gemma
TOP_K=10
APP_PORT=9000
```

```powershell
docker compose up -d
docker compose exec api printenv MODEL_NAME
Invoke-RestMethod http://127.0.0.1:9000/
```

The old URL has changed. Uvicorn still listens on 8000. The container receives updated variables when Compose recreates it.

### Alternative using env_file

```yaml
services:
  api:
    build: .
    ports:
      - "127.0.0.1:${APP_PORT}:8000"
    env_file:
      - .env
```

The first version sends just the three declared values. The second gives the API every variable in .env. If a name appears in both env_file and environment, the explicit environment entry takes priority.

**Try it** • Set APP_NAME to Navigator AI, MODEL_NAME to Gemini, TOP_K to 15 and APP_PORT to 8080. Apply with up -d. Check the response at port 8080. Finish with `docker compose down`.

### Return to the three-service chat-api folder

Use the Compose file at the end of Lesson 09. The following .env is exclusively for the chat application.


Create a new local .env once in this fresh lab directory. Keep it when restarting the database. These commands refuse to replace an existing file.

```powershell
if (Test-Path .env) { throw 'Keep the existing .env file' } else {
    @("APP_PORT=8000", "DB_PASSWORD=$([guid]::NewGuid().ToString('N'))") | Set-Content .env -Encoding ascii
}
docker compose config --quiet
```

Compose substitutes values from .env into the YAML. The shell can override those values. The environment block explicitly passes settings into a service. An env_file block can pass a whole file into a container. Python reads the resulting variables with `os.getenv`. In this example psycopg reads the standard PG variables directly.

**Check understanding** • APP_PORT controls the browser port. Change it to 9000 and run `docker compose up -d` after the initial build. Uvicorn still listens on 8000 inside the container. Update the test URL accordingly.

Keep .env out of Git and the image. This lab uses a disposable password. Anyone with access to container configuration may see it. Use managed secrets for real deployments.


### Debugging missing values

Check the Compose project directory first. A host environment variable can override a .env value during interpolation. Look only at the relevant non-sensitive setting with `Get-Item Env:APP_PORT`. Use `docker compose config --quiet` for validation when the project contains passwords. Full config output may reveal values.

For a secret, confirm presence without displaying it.

```powershell
docker compose exec api python -c "import os; print(bool(os.getenv('PGPASSWORD')))"
```

A restart reuses a container's original settings. A rebuild is needed for changed dependencies and copied code. A runtime-only change normally needs `docker compose up -d`.

---

# Lesson 11 · Build a chat history API

### Design the backend before writing YAML

A user adds a message, then opens the history twice. FastAPI handles HTTP, PostgreSQL keeps the record and Redis saves a short-lived copy of recent results. The application decides when to read and invalidate that copy.

```mermaid
flowchart TD
    A[GET messages] --> B{History cached?}
    B -->|Yes| C[Return Redis result]
    B -->|No| D[Query PostgreSQL]
    D --> E[Cache for 60 seconds]
    E --> F[Return database result]
    G[POST message] --> H[Commit new row]
    H --> I[Delete cached history]
```

### Build the configuration one service at a time

1. Start with api. Choose build because you maintain the Python source. Publish only the browser port.
2. Add db with the official PostgreSQL 17 image. The API connects to db on 5432. PGHOST tells psycopg where to find it.
3. Add redis. Its hostname is redis and the client uses port 6379.
4. Declare records at the top level and mount it under db. This is why volumes appears twice.
5. Define readiness checks before using service_healthy. Check one service at a time with the commands below.

Use compose.yaml from the second half of Lesson 09 and create .env in chat-api as shown in Lesson 10. The following commands work before the API source has been built.

```powershell
docker compose up -d db redis
docker compose ps -a
docker compose exec db pg_isready -U chat -d chat
docker compose exec redis redis-cli ping
```

Look for accepting connections and PONG. If port 8000 is already taken you can set APP_PORT to an available number. Keep the container's port fixed.


### requirements.txt

```text
fastapi>=0.115,<1
uvicorn>=0.30,<1
psycopg[binary]>=3.2,<4
redis>=5,<7
```

### Dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
USER 10001
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

### app.py

```python
import json
import os
from contextlib import asynccontextmanager

import psycopg
import redis
from fastapi import FastAPI
from pydantic import BaseModel, Field

cache = redis.Redis(host=os.environ["REDIS_HOST"], decode_responses=True,
                    socket_connect_timeout=2, socket_timeout=2)
key = "practice:messages"

@asynccontextmanager
async def lifespan(app):
    with psycopg.connect() as db:
        db.execute("CREATE TABLE IF NOT EXISTS messages (id SERIAL PRIMARY KEY, body TEXT NOT NULL)")
    yield

app = FastAPI(lifespan=lifespan)

class Message(BaseModel):
    text: str = Field(min_length=1, max_length=500)

@app.post("/messages", status_code=201)
def save(message: Message):
    with psycopg.connect() as db:
        db.execute("INSERT INTO messages (body) VALUES (%s)", (message.text,))
    cache.delete(key)
    return {"saved": True}

@app.get("/messages")
def history():
    hit = cache.get(key)
    if hit is not None:
        return {"source": "Redis", "messages": json.loads(hit)}
    with psycopg.connect() as db:
        rows = db.execute("SELECT body FROM messages ORDER BY id").fetchall()
    items = [row[0] for row in rows]
    cache.set(key, json.dumps(items), ex=60)
    return {"source": "PostgreSQL", "messages": items}
```

### Start and verify

```powershell
docker compose up --build -d
docker compose ps -a
docker compose logs --tail=30 api
```

Wait for application startup to complete. Open [Swagger UI](http://127.0.0.1:8000/docs) or run the following in PowerShell.

```powershell
$url = 'http://127.0.0.1:8000/messages'
Invoke-RestMethod -Method Post -Uri $url -ContentType 'application/json' -Body '{"text":"What is Docker?"}'
Invoke-RestMethod $url
Invoke-RestMethod $url
docker compose exec redis redis-cli TTL practice:messages
docker compose exec db psql -U chat -d chat -c "SELECT * FROM messages"
```

**What to observe** • POST commits the row and clears the old cache. The first GET loads PostgreSQL and stores the result for 60 seconds. The second GET reads Redis. After expiry, PostgreSQL answers again. A TTL of -2 means the key is absent.

### Prove persistence

```powershell
docker compose down
docker compose up -d
```

After startup, repeat the GET. The old message should remain because records survives ordinary down. Keep the same project directory and volume. Adding `-v` to down deletes the practice database volume.

**Scope** • This local example has one shared history. Use synthetic messages only. Production work includes separate user histories, authorization, pagination, migrations and recovery from Redis failures. A database write can succeed before cache deletion fails, so verify the row before retrying a failed POST.

**Exercise** • Add a second message within 60 seconds. Predict the next source. PostgreSQL should answer because POST invalidated the previous cache.

[Compose quickstart](https://docs.docker.com/compose/gettingstarted/) · [Startup order](https://docs.docker.com/compose/how-tos/startup-order/)


### Inspect each layer of the application

In Swagger UI, select POST /messages and use the JSON body below.

```json
{"text": "What is Docker?"}
```

Expect HTTP 201. Read GET /messages twice in quick succession. A fresh database should produce the following result on the second read.

```json
{"source":"Redis","messages":["What is Docker?"]}
```

```powershell
docker compose exec db psql -U chat -d chat
```

Inside psql, run `SELECT id, body FROM messages ORDER BY id;` then `\q`. Use `docker compose exec redis redis-cli GET practice:messages` for the cached JSON. Read again after expiry and compare sources.

**Why this version uses POST /messages** • The original exercise called the write route /add-message. The runnable lab uses POST and GET on one resource. Both follow the same save, invalidate, read sequence. A JSON body keeps message content out of the query string.

### Four-service assignment

Design a RAG chatbot with the same FastAPI, PostgreSQL and Redis services plus Qdrant. Publish only the API on host port 9000. Add a separate volume for Qdrant. Set QDRANT_URL to http://qdrant:6333 for the API. Avoid reusing records for vector storage.

**Self-check** • Can you identify the service that requires a Dockerfile, two services that own persistent data and the service intended as a disposable cache? FastAPI builds locally. PostgreSQL and Qdrant need their own data directories. Redis can be rebuilt from the database for this use case.

---


# Phase 5 · Debugging and Dockerfiles

# Lesson 12 · Diagnose failures in order

### The first five minutes of a backend incident

Suppose the chatbot returns HTTP 500. The browser has proved the API can receive a request. It has not proved that Redis, PostgreSQL or a vector database works. Record the method, URL, time and error. Reproduce it with synthetic input.

```mermaid
flowchart TD
    A[Request failed] --> B{Engine reachable?}
    B -->|No| C[Check context and Desktop]
    B -->|Yes| D{API running?}
    D -->|No| E[Inspect exit status and traceback]
    D -->|Yes| F{HTTP response received?}
    F -->|No| G[Check port and bind address]
    F -->|Yes| H[Trace failing dependency]
```


Start in the chat-api directory. Save the exact error and the request that caused it. Change one thing and replay that request.

```powershell
docker version
docker compose config --quiet
docker compose ps -a
docker compose logs --tail=60 api
docker compose logs --tail=30 db redis
```

**Interpret the evidence**

- Missing Server section • Check Docker Desktop and `docker context show`.
- YAML error • Check indentation and missing .env values. A valid file can still contain a wrong hostname.
- API exited • Read the last traceback. A missing module belongs in requirements.txt. Rebuild with `docker compose up --build -d api`.
- Name lookup failed • Check the service name and shared network.
- Connection refused • Check that the service is listening on the internal port and ready.
- Authentication failed • Check which user and database the API selected. PostgreSQL initialization variables apply to an empty data directory. Restore matching credentials or rotate the database password deliberately. Preserve the volume.
- Browser unreachable • Run `docker compose port api 8000`. Compare the host port to the URL. Check that Uvicorn listens on 0.0.0.0.
- Old code • Compare `docker compose exec api cat app.py` with your local file. Rebuild files copied by the Dockerfile. For environment changes run `docker compose up -d`.

### Break and repair Redis

```powershell
docker compose stop redis
Invoke-RestMethod http://127.0.0.1:8000/messages
docker compose logs --tail=35 api
docker compose start redis
docker compose exec redis redis-cli ping
docker compose exec api python -c "import socket; print(socket.gethostbyname('redis'))"
docker compose exec api python -c "import redis; print(redis.Redis(host='redis').ping())"
Invoke-RestMethod http://127.0.0.1:8000/messages
```

The first GET should fail in this lab. PONG checks Redis locally. The DNS lookup checks name resolution from the API. True checks the client connection. The final GET verifies the full path. Use your current port if you changed it.

### Read exit codes carefully

0 typically means successful completion. 1 often indicates an application exception. 137 commonly follows SIGKILL, while 143 commonly follows SIGTERM. A forced stop can also produce 137. Check memory evidence before assuming a model exceeded its limit.

```powershell
docker stats --no-stream
docker inspect --format '{{.State.OOMKilled}}' $(docker compose ps -aq api)
```

For a stopped service, exec is unavailable. Use logs and inspect. Record the symptom, evidence, cause, fix and successful request.


### Nine failure drills with fixes

Use only the disposable chat-api project. Restore each change before moving on. Its Python client uses PGHOST. Earlier examples called the equivalent setting DB_HOST.

**1. CLI works but the engine fails**

```powershell
docker --version
docker version
docker context ls
wsl --status
```

The CLI binary can print its own version without a server. A failing Server section suggests the engine, endpoint or context. Confirm the intended local engine before starting containers.

**2. ModuleNotFoundError for redis**

In a scratch copy remove the redis requirement and rebuild. Inspect the traceback. The Redis server runs in its own container. Python also needs the client library in the API image. Restore the requirement and run `docker compose up --build -d api`. When the process has exited use logs, since exec cannot start inside a stopped container.

**3. PostgreSQL connection refused**

Change PGHOST in compose.yaml from db to localhost. Apply the change with up -d. This version opens PostgreSQL during startup, so the API can exit before any requests arrive. Verify the effective value with a temporary command that bypasses application startup.

```powershell
docker compose ps -a
docker compose logs --tail=50 api
docker compose run --rm --no-deps api printenv PGHOST
```

Restore db and run `docker compose up -d`. Confirm GET /messages works.

**4. Host port already allocated**

```powershell
docker ps --format 'table {{.Names}}\t{{.Ports}}'
Get-NetTCPConnection -LocalPort 8000 -State Listen | ForEach-Object { Get-Process -Id $_.OwningProcess }
```

Change APP_PORT to 9000 in .env if needed. Apply with up -d and visit port 9000. The inside port stays 8000. Avoid terminating an unrelated project.

**5. Old code after restart**

```powershell
docker compose exec api cat /app/app.py
docker compose up --build -d api
```

Check the file before and after. If the new image has correct files but the service sees old ones, inspect mount targets. A bind mount can hide the image copy.

**6. Python reads None**

```powershell
docker compose exec api printenv REDIS_HOST
docker compose exec api python -c "import os; print(bool(os.getenv('PGPASSWORD')))"
```

An entry in .env for substitution is only passed through to the service if configured. Check environment or env_file and run up -d. Avoid printing credentials.

**7. Password authentication failed**

A database volume may contain a password set during its first initialization. Restore the matching configuration. For authorized password rotation in this lab, open `docker compose exec db psql -U chat -d chat` and run `\password chat` at its prompt. Update DB_PASSWORD in .env to match and recreate affected services. Never delete the database to correct a password.

**8. Running API, unreachable browser**

```powershell
docker compose port api 8000
docker compose exec api python -c "import urllib.request; print(urllib.request.urlopen('http://127.0.0.1:8000/openapi.json').status)"
```

If the internal request succeeds but the laptop fails, compare the published port and Uvicorn bind address. The chat app exposes /docs, /openapi.json and /messages. A 404 at / can be perfectly normal.

**9. Embedding process exits under load**

Check OOMKilled above and read the host logs. Track memory while the model loads and during a large batch. Reduce batch size and worker count one at a time. Recheck latency and memory. Multiple workers can each hold model weights. A manual SIGKILL can also produce 137.

### Extend the method to a vector database

If the API logs identify qdrant:6333, check the Qdrant service logs, DNS, then TCP from the API container. This requires the optional Qdrant service.

```powershell
docker compose logs --tail=100 qdrant
docker compose exec api python -c "import socket; print(socket.gethostbyname('qdrant'))"
docker compose exec api python -c "import socket; s=socket.create_connection(('qdrant',6333),timeout=3); print('Connected'); s.close()"
```

A successful TCP connection still leaves authentication, collection names, vector dimensions and query logic to verify. Repeat the original request after the repair.

**Practice record** • For each failure record symptom, first command, useful evidence, fix and repeat request. A useful incident note says exactly which service failed and what proved recovery.

---

# Lesson 13 · Write a Dockerfile from the startup command

### Translate your normal development steps

If you can start the application from a clean Python environment, you already know most of the Dockerfile. Separate setup operations from the one command that should keep running.

| Local step | Dockerfile choice |
|---|---|
| Select Python 3.11 | FROM python:3.11-slim |
| Change to application directory | WORKDIR /app |
| Bring in the dependency list | COPY requirements.txt . |
| Install packages | RUN pip install --no-cache-dir -r requirements.txt |
| Bring in Python code | COPY app.py . |
| Start the process | CMD ["python", "app.py"] |

### RUN and CMD happen at different times

Building one image can install NumPy once. Ten containers starting from that image each run their own Python process. RUN can appear many times. The final CMD in a stage supplies the effective default. Using RUN to start a server can leave the build waiting forever.


Ask which Python version the app uses, which system tools it needs, which files must be present and how you normally launch it. Follow the order of the Phase 4 Dockerfile.

- **FROM and WORKDIR** choose the base and the directory for later operations.
- **COPY** brings in ordinary files. **ADD** can also extract supported local tar archives. Use COPY when plain copying is enough.
- **RUN** installs dependencies during the build. Starting Uvicorn here would keep the build occupied.
- **CMD** supplies the default startup command. The exec form uses a JSON array and avoids an extra shell.
- **ENTRYPOINT** sets the executable. With an exec-form entrypoint, arguments after the image replace CMD and are passed to that executable.
- **ARG** supplies a build input. **ENV** stores a default environment value for subsequent steps and containers. Keep credentials out of both.
- **USER** selects the account. Grant write access only to required directories.
- **EXPOSE** documents a port. Publish with `-p` or Compose ports.
- **HEALTHCHECK** runs a probe. Unhealthy status alone does not restart a process.

### Experiment with default arguments

In a separate empty folder, save this Dockerfile.

```dockerfile
ARG PYTHON_VERSION=3.11
FROM python:${PYTHON_VERSION}-slim
ENV TOP_K=5
ENTRYPOINT ["python", "-c", "import os,sys; print(sys.argv[1], os.environ['TOP_K'])"]
CMD ["demo-model"]
```

```powershell
docker build --build-arg PYTHON_VERSION=3.12 -t d13-tool .
docker run --rm d13-tool
docker run --rm -e TOP_K=10 d13-tool second-model
docker run --rm --entrypoint python d13-tool --version
```

Expect demo-model 5, then second-model 10, then Python 3.12.x. The input argument and TOP_K changed without rebuilding. The final command replaces the entrypoint itself.

**Independent task** • Write a Dockerfile for main.py with a FastAPI object named app. Install requirements first, use /backend, listen on port 8080, then publish it locally on 9000. Check your answer by opening /docs and explaining which port the browser used.

[Dockerfile reference](https://docs.docker.com/reference/dockerfile/) · [Compose CLI](https://docs.docker.com/reference/cli/docker/compose/)


### CMD and ENTRYPOINT through an actual prediction script

Create predict.py in a fresh folder.

```python
import sys
print("Selected model:", sys.argv[1])
```

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY predict.py .
ENTRYPOINT ["python", "predict.py"]
CMD ["gemma"]
```

```powershell
docker build -t model-demo .
docker run --rm model-demo
docker run --rm model-demo llama
docker run --rm model-demo mistral
docker run --rm --entrypoint python model-demo --version
```

| Invocation after the image | Effective command |
|---|---|
| No arguments | python predict.py gemma |
| llama | python predict.py llama |
| mistral | python predict.py mistral |

With only `CMD ["python", "predict.py", "gemma"]`, an argument of llama replaces the entire default and Docker looks for an executable called llama. Use CMD alone for a service that may need a debugging override. Use an exec-form ENTRYPOINT with CMD when callers mainly supply arguments to a known tool.

### Shell form and exec form

```dockerfile
CMD python app.py
```

Shell form uses a shell, which can expand variables and interpret operators. An intermediate shell can complicate signal delivery. The following exec form launches Python directly. Each argument is a separate JSON string. To use TOP_K here, read os.environ in Python.

```dockerfile
CMD ["python", "app.py"]
```

### COPY and ADD

```dockerfile
COPY src/ ./src/
COPY model.pkl /models/
ADD dataset.tar.gz /data/
```

The first two copy files. ADD can unpack supported local tar archives and fetch remote sources. Prefer COPY for normal project files. Inspect the context and .dockerignore before investigating a missing source.

### ARG and ENV

Use ARG before FROM to select a Python version. To refer to that same build argument later within a stage, redeclare ARG inside it. Use ENV for runtime defaults. A runtime override takes precedence when a container is created.

```dockerfile
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
```

These settings help logs appear immediately and prevent Python writing .pyc files. Keep passwords out of both ARG and ENV in the image.

### EXPOSE, USER and HEALTHCHECK

```dockerfile
RUN useradd --create-home appuser
USER appuser
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --retries=3 CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health',timeout=3)"
```

This fragment assumes a Debian-based image with useradd and the Lesson 08 health endpoint. Inside that same container, checking loopback is correct. Docker marks consecutive failures unhealthy. Decide separately how a supervisor should respond.

### Three working patterns

**Simple script** • Use the first-image Dockerfile from Lesson 04 and supply app.py.

**Prediction with a local trained model** • Supply a compatible dependency list, your own trusted model and a predict.py that reads it.

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY predict.py model.pkl ./
CMD ["python", "predict.py"]
```

**RAG backend** • Each copied folder must exist. Supply Uvicorn and FastAPI in requirements.txt and define app in main.py.

```dockerfile
FROM python:3.11-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .
COPY agents/ ./agents/
COPY services/ ./services/
COPY prompts/ ./prompts/
COPY utils/ ./utils/
USER 10001
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Answer key · Document processor

Use Python 3.12, TOP_K of 10 and only the services, utils and prompts directories. The following assumes all three exist beside main.py.

```dockerfile
FROM python:3.12-slim
WORKDIR /backend
ENV TOP_K=10
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .
COPY services/ ./services/
COPY utils/ ./utils/
COPY prompts/ ./prompts/
EXPOSE 8080
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
```

```powershell
docker build -t document-processor:v1 .
docker run -d --name d13-doc -p 127.0.0.1:9000:8080 -e TOP_K=20 document-processor:v1
docker exec d13-doc printenv TOP_K
docker logs d13-doc
docker stop d13-doc
docker rm d13-doc
```

Expect 20 inside the container. The browser uses port 9000. The application listens on 8080. A different runtime TOP_K does not require a new image.

---


# Phase 6 · Optimization, security and deployment

# Lesson 14 · Reduce image size with a second build stage

**Extension lab** • Before optimizing, identify what takes space. A 5 GB image could contain training data, a compiler, cached downloads or a genuinely large model. Each has a different fix.

```powershell
docker build -t d14:baseline .
docker history d14:baseline
docker system df -v
```

If the large layer is COPY, inspect .dockerignore. If pip dominates, examine runtime dependencies. If a GPU wheel is installed for a CPU-only service, review the framework's supported CPU distribution. When compilation tools dominate, separate stages can help.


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


### Measure the trade-off

```powershell
Measure-Command { docker build -f Dockerfile.multi -t d14:runtime . }
docker image inspect d14:baseline d14:runtime --format '{{.Size}}'
docker history d14:runtime
```

Compare a first build, a warm repeat and a source-only change. Include the platform, Dockerfile, image size in bytes, build duration in seconds and import result. A warm build measures cache reuse. A smaller image mainly helps storage and distribution. Inference latency depends on the running model and hardware.

**Platform check** • Inspect the target architecture with `docker info --format '{{.Architecture}}'`. Test native Python extensions on the intended architecture. For a local single-target test where emulation is available, use `docker buildx build --platform linux/amd64 --load -t d14:amd64 .`. Emulation can be slower than a native builder.

**Independent task** • Remove the illustrative compiler when all dependencies provide compatible wheels. Compare both final images and justify the simpler option if the extra stage provides no benefit.

---

# Lesson 15 · Protect credentials and limit permissions

**Extension lab** • Separate three questions. Does the builder need credentials to fetch a private dependency? Does the running application need an API key? Which files should the application be allowed to change? Answer each before choosing a mechanism.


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


### Build-only credentials

A private dependency may require authentication only while pip runs. In a build stage that already has requirements.txt, a temporary BuildKit mount can provide pip configuration.

```dockerfile
RUN --mount=type=secret,id=pipconf,target=/etc/pip.conf,required=true pip install --no-cache-dir -r requirements.txt
```

For an authorized private index, use `docker build --secret id=pipconf,src=PATH_TO_PRIVATE_CONFIG .` with the actual path outside the context. Avoid commands that echo the credential or copy it into a layer.

### Runtime permissions

```powershell
docker run --rm --user 10001 --read-only --tmpfs /tmp:rw,size=16m --cap-drop ALL python:3.11-slim python -c "from pathlib import Path; Path('/tmp/probe').write_text('ok'); print('temporary write succeeded')"
```

Writing to /tmp is intentional. For a real service, inventory upload directories, package caches and database locations before making the root filesystem read-only. Restrict mounts, avoid privileged mode and leave the Docker socket outside the container.

**Release review** • Record base provenance, dependency lock files, a software bill of materials and image scan results. Verify release signatures or attestations through the organization's approved process. If a credential appears in an image, revoke or rotate it promptly and rebuild without it. Deleting a file in a later layer leaves earlier copies accessible.

---

# Lesson 16 · Package an ML workload

**Extension lab** • A model service includes more than a web server. Its lifecycle includes obtaining an artifact, validating preprocessing, loading weights, accepting requests and releasing memory. A readiness check should reflect whether inference can actually run.


A training container writes a model. An inference container loads a known model version. A cache stores files that can be downloaded again. Decide which data is expensive to recreate and which needs an independent backup.

### CPU exercise

```powershell
docker volume create d16-model
docker run --rm -v d16-model:/models python:3.11-slim python -c "from pathlib import Path; Path('/models/threshold').write_text('0.85')"
docker run --rm -v d16-model:/models:ro python:3.11-slim python -c "from pathlib import Path; t=float(Path('/models/threshold').read_text()); print(0.9 >= t)"
```

Expect True. The first process produces a tiny parameter file and the second consumes it read-only. This simulates artifact handoff. For real models, record the model revision, tokenizer, preprocessing and evaluation metrics together. Measure load time, first request latency, steady-state latency and memory per worker.

**Optional GPU path** • On compatible Windows systems check the NVIDIA driver and Docker Desktop WSL 2 backend first. Follow the linked GPU validation command before adding a model. Use an appropriate CUDA-enabled framework image with `--gpus all` and verify device availability from the framework. If memory runs out, measure worker count and batch size first. Check GPU usage separately from Docker stats.


### From a training job to a loaded service

```mermaid
flowchart TD
    A[Training container] --> B[Versioned model artifact]
    B --> C[Validation job]
    C --> D[Inference container]
    D --> E[Readiness check]
    E --> F[Prediction request]
```

Choose an image-bundled model when a small fixed model must travel with the app. Use an external model store or read-only mount for larger weights that change independently. A named model cache avoids repeated downloads on the same machine. A cache can be evicted, so retain the source revision and checksum independently.

**Compare three workloads**

- Batch scoring starts a process, reads a dataset, writes output and exits. Success can be exit 0 with a verified output row count.
- An embedding API loads a model at startup and waits for requests. Measure first-request latency separately from warm throughput.
- A document worker takes queued tasks and retries transient failures. Make each task safe to repeat by using a stable document identifier.

**Exercise** • Run the demo model with 0.8 and 0.9. Predict which result changes. Verify that a writer cannot modify the read-only inference mount. To remove only the practice parameter volume after finishing, use `docker volume rm d16-model`.

**GPU troubleshooting** • First confirm the GPU on the host, then in a validation container, then inside the framework. If the framework reports no device despite successful validation, check the installed package variant. For a local LLM server such as Ollama or vLLM, benchmark the same model revision, precision, context size and concurrent request count before comparing timings.

---

# Lesson 17 · Registry and continuous integration

**Extension lab** • A Git repository stores the source used to create a build. A registry stores the packaged image. Pushing a Dockerfile to GitHub by itself does not upload a runnable image.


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


### A complete CI example

Save the following file as .github/workflows/smoke.yml at the repository root. Its working directory assumes the lab layout in the GitHub copy. The cleanup removes only the disposable CI project's volumes.

```yaml
name: Chat API smoke test
on: [push, pull_request]
permissions:
  contents: read
jobs:
  smoke:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    defaults:
      run:
        working-directory: labs/chat-api
    steps:
      - uses: actions/checkout@v4
      - name: Start disposable stack
        run: |
          echo "DB_PASSWORD=$(openssl rand -hex 20)" > .env
          docker compose up -d --build
      - name: Check the database and cache
        run: |
          url=http://127.0.0.1:8000/messages
          curl -fsS --retry 15 --retry-connrefused --retry-delay 2 http://127.0.0.1:8000/openapi.json >/dev/null
          curl -fsS -H 'Content-Type: application/json' -d '{"text":"hello"}' "$url"
          for source in PostgreSQL Redis
          do
            curl -fsS "$url" | jq -e --arg src "$source" '.source == $src and .messages == ["hello"]'
          done
      - name: Show errors
        if: failure()
        run: docker compose logs --tail=40
      - name: Remove CI resources
        if: always()
        run: docker compose down -v
```

**Read the checks** • The runner builds the API and waits for its OpenAPI endpoint. POST writes a synthetic message. The first GET proves PostgreSQL can answer and the second proves Redis has the same message. A failure shows service logs. The final step runs even after a failed assertion.

**Publishing practice** • Design a release job that runs after the smoke test on an approved release event. Use a registry-specific token with minimal scope. Tag with a commit plus a readable release version. Record the pushed digest. Limit untrusted pull requests to the build-and-test job.

**Checkpoint** • If the same source tag produces a different base image next week, which identifier lets you deploy the exact original release? The recorded registry digest.

---

# Lesson 18 · Deploy and roll back

**Extension lab** • A functioning local stack still needs a release plan. Record which environment receives the deployment, what success looks like and which image can restore the last healthy version.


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


### Deployment checklist for a Linux VM

- **Network** • Point the domain to the intended server. Configure HTTPS at the proxy. Allow only required inbound traffic and restrict administrative access. Verify that database and cache ports are internal.
- **Storage** • Protect credentials and database backups separately. Decide which uploads and vector data must survive host loss. Document retention and practice a restore.
- **Availability** • Use readiness checks, graceful shutdown and bounded timeouts. Choose a restart policy for unexpected exits. A health check alone does not restart the process.
- **Observability** • Rotate logs. Capture error rate, latency percentiles, CPU, RAM, disk, queue length and connection pool usage. Prometheus can collect metrics and Grafana can visualize them.
- **Release strategy** • A simple replacement may briefly interrupt requests. A blue-green deployment starts a second environment and switches traffic after verification. A rolling deployment replaces replicas gradually when the infrastructure supports it.

### Practice a rollback decision

Suppose version B doubles response latency but still returns HTTP 200. Compare identical requests, look for slow dependency calls and check the accepted latency goal. When that goal is breached, revert to the recorded image if schema compatibility permits. Verify both new writes and existing reads. Document the release ID and result.

**When to consider Kubernetes** • A workload spread across hosts may need coordinated scheduling, rolling updates and recovery after a node fails. Start by identifying those requirements. A Compose file remains useful for local development even if production uses an orchestrator.

---

# Capstone · Build an independent document assistant

### Project brief

Build a document assistant that answers from uploaded documents and shows the supporting passages. Treat this as an independent implementation assignment. Start from the chat lab and add one component at a time.

```mermaid
flowchart TD
    U[Browser] --> P[HTTPS proxy]
    P --> F[Next.js frontend]
    P --> A[FastAPI]
    A --> D[PostgreSQL]
    A --> R[Redis queue]
    R --> W[Celery worker]
    W --> S[Document storage]
    W --> E[Embedding service]
    E --> Q[Qdrant]
    A --> Q
    A --> L[LLM service]
```

**Request flow** • The API saves a document record and queues processing. The worker extracts text, splits it into passages and stores embeddings with source metadata. During a question, the API resolves the user scope, retrieves allowed passages and sends context to the model. The answer includes a document and page reference.


Extend the chat lab in four milestones.

1. Add an upload endpoint. Store document metadata in PostgreSQL and the original file in persistent storage. Reject an unsupported file with an understandable response.
2. Add a worker that extracts text and produces embeddings. Store vectors in Qdrant. Indexing the same document twice should avoid duplicate records.
3. Retrieve passages, return a source reference and handle an empty result. Derive user scope from authenticated identity. Test that a second user cannot retrieve the first user's documents or cached answers.
4. Replace the API container and verify data survives. Stop the cache and check fallback behavior. Restore a backup into a separate environment and demonstrate rollback.

**Evidence for the README** • Include the architecture, setup from a clean checkout, sample request and response, measured image sizes, cold and warm build times, one debugging incident and the recovery procedure. Keep private data, real logs and credentials out of screenshots.

[Multi-stage builds](https://docs.docker.com/build/building/multi-stage/) · [Secrets](https://docs.docker.com/build/building/secrets/) · [GPU on Windows](https://docs.docker.com/desktop/features/gpu/) · [GitHub Actions](https://docs.docker.com/build/ci/github-actions/) · [Deployment](https://docs.docker.com/compose/how-tos/production/)


### Acceptance tests

| Test | Evidence to keep |
|---|---|
| Fresh checkout | Setup commands, expected endpoints and no real credentials |
| Duplicate upload | Same document submitted twice with stable vector count |
| Retrieval | A known fact returns a supporting page |
| Missing evidence | A question outside the documents produces an explicit fallback |
| Isolation | A second test user cannot read the first user's content |
| Dependency outage | API returns the documented fallback or error |
| Replacement | Saved records remain after replacing the backend |
| Recovery | A separate restored database contains the expected record |
| Rollback | Previous image serves a known query after a simulated bad release |

**Final interview prompt** • Explain how one PDF reaches the vector database, which service owns each file, which dependencies the API needs at startup and which checks would identify a failed ingestion job. Include one actual limitation from your testing.

---

