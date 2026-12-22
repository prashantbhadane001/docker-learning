# Secure FastAPI project

From this folder in PowerShell with Docker Desktop running in Linux container mode. Use only synthetic data.

The prediction is simulated. The server only checks for a nonempty demo key. It does not authenticate requests.

```powershell
New-Item -ItemType Directory -Force secrets
if (!(Test-Path ./secrets/api_key.txt)) { Set-Content ./secrets/api_key.txt "demo-key-123" -Encoding ascii }
docker compose config --quiet
docker compose up --build -d
docker compose ps -a
docker compose logs --tail 40 api
Invoke-RestMethod http://localhost:8000/health
```
Wait for startup before testing. Expect appuser, UID 10001, a failed write in /app and a successful write in /tmp.

```powershell
docker compose exec api whoami
docker compose exec api id
docker compose exec api touch /app/test.txt
docker compose exec api touch /tmp/test.txt
docker compose exec api ls /tmp
docker compose exec api ls /run/secrets
docker compose exec api python -c "from pathlib import Path; print(bool(Path('/run/secrets/api_key').read_text().strip()))"
Invoke-RestMethod -Uri "http://localhost:8000/predict" -Method Post -ContentType "application/json" -Body '{"text":"I love artificial intelligence"}'
docker stats --no-stream
docker scout quickview secure-ai-backend:v1
docker scout cves secure-ai-backend:v1
docker compose down
```
