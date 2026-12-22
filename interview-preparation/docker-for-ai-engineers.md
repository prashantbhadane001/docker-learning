# Docker For Ai Engineers

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/16.md)

Practice explaining this question in your own words.

**Extension lab** • A model service includes more than a web server. Its lifecycle includes obtaining an artifact, validating preprocessing, loading weights, accepting requests and releasing memory. A readiness check should reflect whether inference can actually run.

### CPU exercise

```powershell
docker volume create d16-model
docker run --rm -v d16-model:/models python:3.11-slim python -c "from pathlib import Path; Path('/models/threshold').write_text('0.85')"
docker run --rm -v d16-model:/models:ro python:3.11-slim python -c "from pathlib import Path; t=float(Path('/models/threshold').read_text()); print(0.9 >= t)"
```

Expect True. The first process produces a tiny parameter file and the second consumes it read-only. This simulates artifact handoff. For real models, record the model revision, tokenizer, preprocessing and evaluation metrics together. Measure load time, first request latency, steady-state latency and memory per worker.

**Optional GPU path** • On compatible Windows systems check the NVIDIA driver and Docker Desktop WSL 2 backend first. Follow the linked GPU validation command before adding a model. Use an appropriate CUDA-enabled framework image with `--gpus all` and verify device availability from the framework. If memory runs out, measure worker count and batch size first. Check GPU usage separately from Docker stats.
