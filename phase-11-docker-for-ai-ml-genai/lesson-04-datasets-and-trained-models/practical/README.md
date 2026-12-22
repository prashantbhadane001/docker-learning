Build ml-training:v1 using lesson 11.3 first. Run each command from this folder. The named volume and bind mount are independent.

A bind mount exposes model files in Explorer. A named volume lets Docker manage the path. Grant the trainer write access and mount the same storage read-only for inference.

```powershell
New-Item -ItemType Directory -Force models
docker run --rm -v "${PWD}/models:/app/models" ml-training:v1
docker volume create ml-models
docker run --rm -v ml-models:/app/models ml-training:v1
docker run --rm -v ml-models:/app/models:ro python:3.11-slim ls /app/models
```
