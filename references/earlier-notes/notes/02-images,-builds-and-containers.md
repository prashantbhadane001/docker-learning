# Phase 2 · Images, builds and containers

[Course index](../README.md)

**Goal** • Build a scoring tool and prove which changes require a new image. Use a fresh folder named `predictor` for this phase.

## 04 · Dockerfile, image and container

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

## 05 · Layers, build cache and versioning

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

## 06 · Manage a container through its lifecycle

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

[Phase 3 · Storage and networking](03-storage-and-networking.md)
