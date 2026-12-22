# Serving models with FastAPI

From this folder in PowerShell with Docker Desktop running in Linux container mode. Use only synthetic data.

Use the image built in 11.3. Only load trusted model files.

```powershell
New-Item -ItemType Directory -Force models
docker run --rm -v "${PWD}/models:/app/models" ml-training:v1
docker build -t ml-api:v1 .
docker run -d --name ml-api -p 127.0.0.1:8000:8000 -v "${PWD}/models:/app/models:ro" ml-api:v1
docker logs ml-api
Invoke-RestMethod -Method Post -Uri http://localhost:8000/predict -ContentType application/json -Body '{"sepal_length":5.1,"sepal_width":3.5,"petal_length":1.4,"petal_width":0.2}'
docker rm -f ml-api
```
Wait until startup completes. Expected prediction is 0.
