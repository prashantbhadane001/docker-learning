Use a dummy key only. Expect True.

```powershell
New-Item -ItemType Directory -Force secrets
if (!(Test-Path ./secrets/openai_key.txt)) { Set-Content ./secrets/openai_key.txt demo-api-key -Encoding ascii }
docker compose up --build
docker compose down
```
