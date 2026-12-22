Copy .env.example to .env and use a dummy value. An empty variable prints False.

```powershell
docker build -t secure-app .
docker run --rm --env-file .env secure-app
```
