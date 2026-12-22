# Phase 1 · Foundations and isolation

[Course index](../README.md)

**Goal** • Run two Python versions, explain why a container stops and trace a command from PowerShell to the Linux kernel.

## 01 · Why Docker exists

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

## 02 · Choose the right isolation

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

## 03 · Follow a Docker command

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

[Phase 2 · Images, builds and containers](02-images,-builds-and-containers.md)
