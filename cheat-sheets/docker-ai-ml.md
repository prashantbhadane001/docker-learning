# Docker Ai Ml

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/16.md)

```powershell
docker volume create d16-model
docker run --rm -v d16-model:/models python:3.11-slim python -c "from pathlib import Path; Path('/models/threshold').write_text('0.85')"
docker run --rm -v d16-model:/models:ro python:3.11-slim python -c "from pathlib import Path; t=float(Path('/models/threshold').read_text()); print(0.9 >= t)"
```
