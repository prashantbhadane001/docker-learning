# 1.10 · First Docker container

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Try two Python runtimes

```powershell
python --version
docker run --name d01-py311 python:3.11-slim python --version
docker run --name d01-py312 python:3.12-slim python --version
docker ps -a --filter "name=d01-"
python --version
```

The first Python command uses your laptop's interpreter. Skip both local checks if Python is unavailable. Docker pulls missing images, starts each interpreter and prints its version. The local Python version stays the same.

**Read the command** • In `docker run [options] IMAGE [command]`, options before the image tell Docker what to do. Words after the image specify the program and its arguments.

**Checkpoint** • Both containers should show Exited (0). Python completed its task. A batch scoring job can end the same way. A web server normally stays alive to accept requests.

```powershell
docker rm d01-py311 d01-py312
```

**Full saved reading** · [Lesson 01 · Why Docker exists](../../references/saved-course/lessons/01.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-09-wsl-and-linux-containers/README.md) · [Next lesson](../lesson-11-docker-command-internal-flow/README.md)
