# 2.1 · Docker image

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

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

**Full saved reading** · [Lesson 04 · Dockerfile, image and container](../../references/saved-course/lessons/04.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../../phase-01-docker-fundamentals/lesson-12-practical-and-common-errors/README.md) · [Next lesson](../lesson-02-docker-container/README.md)
