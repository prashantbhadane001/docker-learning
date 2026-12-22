The Redis health check should return ok.

```powershell
docker compose up -d --build
docker compose ps
Invoke-RestMethod http://localhost:8000/
docker compose down
```
