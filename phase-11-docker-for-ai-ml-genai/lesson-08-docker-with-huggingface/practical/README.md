# Docker with huggingface

From this folder in PowerShell with Docker Desktop running in Linux container mode. Use only synthetic data.



```powershell
docker compose up --build
docker compose run --rm sentiment
docker compose down
```
Compare downloads on both runs. The named cache survives down. Adding -v would remove the project volume.
