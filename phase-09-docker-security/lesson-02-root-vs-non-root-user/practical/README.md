# 9.2 · Root vs non root user

Configuration or code excerpt. Substitute local dependencies before use.

- [main.py](main.py)
- [requirements.txt](requirements.txt)
- [.dockerignore](.dockerignore)
- [Dockerfile](Dockerfile)

Many base images start with UID 0. A process running as root inside the container has more power there. Install dependencies before USER appuser. Create the account with RUN useradd --create-home --uid 10001 appuser. After USER appuser, verify whoami returns appuser.

```powershell
docker run --rm python:3.12-slim whoami
docker build -t secure-app .
docker run --rm secure-app whoami
```


[Related saved reading and practice](../../../references/saved-course/lessons/15.md) · [Lesson](../README.md)
