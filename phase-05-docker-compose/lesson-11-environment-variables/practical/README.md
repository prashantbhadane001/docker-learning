Copy .env.example to .env first.

```powershell
docker compose up -d --build
docker compose ps
Invoke-RestMethod http://localhost:8000/
docker compose down
```
