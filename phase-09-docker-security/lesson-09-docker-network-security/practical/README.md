# 9.9 · Docker network security

Configuration or code excerpt. Substitute local dependencies before use.

- [compose.yaml](compose.yaml)

Publish FastAPI on 127.0.0.1:8000:8000 for local testing. Keep database ports unpublished. Place Redis and PostgreSQL on a private internal network. Connect the API to both networks for external AI calls. Use postgres:5432 and redis:6379 inside Compose.

[Related saved reading and practice](../../../references/saved-course/lessons/15.md) · [Lesson](../README.md)
