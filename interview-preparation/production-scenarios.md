# Production Scenarios

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/18.md)

Practice explaining this question in your own words.

**Extension lab** • A functioning local stack still needs a release plan. Record which environment receives the deployment, what success looks like and which image can restore the last healthy version.

### Rehearse locally with a separate project

Run from the lab directory with .env already configured and port 8099 free. The new project name gives the rehearsal its own volume.

```powershell
$env:APP_PORT = '8099'
docker compose -p chat-rehearsal up --build -d
docker compose -p chat-rehearsal ps -a
docker compose -p chat-rehearsal logs --tail=30 api
```

Once ready, request `http://127.0.0.1:8099/messages`. Use `docker compose -p chat-rehearsal down` and `Remove-Item Env:APP_PORT` when finished. The rehearsal volume remains available. Consider orchestration when you need to schedule across hosts, recover from host failure or coordinate rolling updates.
