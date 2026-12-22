# Containerizing ML model

From this folder in PowerShell with Docker Desktop running in Linux container mode. Use only synthetic data.



```powershell
docker build -t ml-training:v1 .
docker run --name training-container ml-training:v1
docker ps -a
docker cp training-container:/app/models ./models
docker rm training-container
```
Expect Model trained successfully and Exited (0). Copy models into the 11.5 practical folder before starting the API.
