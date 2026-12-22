# Docker Security

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/15.md)

```yaml
services:
  reader:
    image: python:3.11-slim
    secrets: [demo]
    command: ["python", "-c", "from pathlib import Path; print(Path('/run/secrets/demo').is_file())"]
secrets:
  demo:
    file: ./demo.txt
```

```powershell
Set-Content demo.txt 'dummy-value'
docker compose run --rm reader
```

```dockerfile
RUN --mount=type=secret,id=pipconf,target=/etc/pip.conf,required=true pip install --no-cache-dir -r requirements.txt
```

```powershell
docker run --rm --user 10001 --read-only --tmpfs /tmp:rw,size=16m --cap-drop ALL python:3.11-slim python -c "from pathlib import Path; Path('/tmp/probe').write_text('ok'); print('temporary write succeeded')"
```
