# Local chat history

Use synthetic data. All users share one history. Run from this folder in PowerShell. Generate .env only once.

```powershell
if (Test-Path .env) { throw 'Keep the existing .env file' } else {
    @("APP_PORT=8000", "DB_PASSWORD=$([guid]::NewGuid().ToString('N'))") | Set-Content .env -Encoding ascii
}
docker compose config --quiet
docker compose up --build -d
docker compose ps -a
docker compose logs --tail=30 api
```

When Uvicorn is ready, save one message and read twice within one minute.

```powershell
$url = 'http://127.0.0.1:8000/messages'
Invoke-RestMethod -Method Post -Uri $url -ContentType 'application/json' -Body '{"text":"What is Docker?"}'
Invoke-RestMethod $url
Invoke-RestMethod $url
docker compose exec redis redis-cli TTL practice:messages
docker compose exec db psql -U chat -d chat -c "SELECT * FROM messages"
```

Expect PostgreSQL then Redis. Stop with `docker compose down`. The database persists. [Full walkthrough](../../../references/saved-course/notes/04-compose-and-the-chat-api.md)
