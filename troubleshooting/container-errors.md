# Container Errors

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/06.md)

### Pick a command by the current state

```mermaid
stateDiagram-v2
    [*] --> Created: create
    Created --> Running: start
    Running --> Paused: pause
    Paused --> Running: unpause
    Running --> Exited: finish or stop
    Exited --> Running: start
    Exited --> [*]: remove
```

A container can also show Restarting while a restart policy retries a failed process. Inspect its logs before increasing the retry count.



### Exit codes through a controlled failure

```powershell
docker run --name d06-fail python:3.11-slim python -c "raise RuntimeError('missing model')"
docker logs d06-fail
docker inspect --format '{{json .State}}' d06-fail
docker rm d06-fail
```

Expect the traceback and exit 1. For a failed docker run, 125 commonly indicates a Docker invocation error, 126 an executable that cannot run and 127 a command that cannot be found. A successful one-shot job often exits 0. See Lesson 12 for signals and OOM diagnosis.

**Independent exercise** • Run practice-api at 127.0.0.1:8083. Record its ID. Pause, unpause, stop and start. Check the ID again, then remove the container and confirm its image remains. A stopped container reserves its name until removed.
