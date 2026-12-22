# Complete ML project

From this folder in PowerShell with Docker Desktop running in Linux container mode. Use only synthetic data.

Educational dataset only. Do not use for clinical decisions. UID 10001 must be able to write to models.

```powershell
New-Item -ItemType Directory -Force models
docker compose config --quiet
docker compose up --build -d
docker compose ps -a
docker compose logs --tail 40 api
Invoke-RestMethod http://localhost:8000/health
docker compose logs trainer
Get-ChildItem ./models
Invoke-RestMethod -Uri http://localhost:8000/predict -Method Post -ContentType application/json -InFile ./sample.json
```
Expect the trainer to exit with code 0 and the API to stay running. Check /docs after startup. To retrain, change n_estimators to 200 in train.py. A restart loads the newly saved model.

```powershell
docker compose build trainer
docker compose run --rm trainer
docker compose restart api
docker compose down
```
