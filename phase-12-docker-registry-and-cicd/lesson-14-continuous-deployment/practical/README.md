# 12.14 · Continuous deployment

Configuration or code excerpt. Substitute local dependencies before use.

- [.env.example](.env.example)
- [compose.yaml](compose.yaml)

Set IMAGE_TAG on the server and use image ghcr.io/prashant/ai-backend:${IMAGE_TAG}. Pull fetches layers. Up reconciles containers. Restart alone keeps the previous image.

```powershell
docker compose pull
docker compose up -d
```


[Related saved reading and practice](../../../references/saved-course/lessons/18.md) · [Lesson](../README.md)
