# Docker Cicd

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/17.md)

```powershell
$revision = git rev-parse --short HEAD
docker build --pull -t "chat-api:$revision" .
docker run --rm "chat-api:$revision" python -c "import fastapi, psycopg, redis, uvicorn"
docker image inspect "chat-api:$revision" --format '{{.Id}}'
```

```yaml
name: Chat API smoke test
on: [push, pull_request]
permissions:
  contents: read
jobs:
  smoke:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    defaults:
      run:
        working-directory: labs/chat-api
    steps:
      - uses: actions/checkout@v4
      - name: Start disposable stack
        run: |
          echo "DB_PASSWORD=$(openssl rand -hex 20)" > .env
          docker compose up -d --build
      - name: Check the database and cache
        run: |
          url=http://127.0.0.1:8000/messages
          curl -fsS --retry 15 --retry-connrefused --retry-delay 2 http://127.0.0.1:8000/openapi.json >/dev/null
          curl -fsS -H 'Content-Type: application/json' -d '{"text":"hello"}' "$url"
          for source in PostgreSQL Redis
          do
            curl -fsS "$url" | jq -e --arg src "$source" '.source == $src and .messages == ["hello"]'
          done
      - name: Show errors
        if: failure()
        run: docker compose logs --tail=40
      - name: Remove CI resources
        if: always()
        run: docker compose down -v
```
