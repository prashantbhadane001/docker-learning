# 10.1 · Advanced Docker compose

> Outline plus related reading. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Extend the design to three services

Create a separate chat-api folder. The following Compose file belongs with Lesson 11's Python code. Save it now, then configure the environment in Lesson 10.


The Dockerfile builds the Python image. Compose describes which containers to run together. The project network gives each service a hostname matching its YAML key.

Start with this mental translation of the commands you already know.

- `docker build .` becomes `build: .` under api.
- `docker run redis:7-alpine` becomes `image: redis:7-alpine` under redis.
- `-p` becomes ports. Only the API needs a browser connection.
- `-e` becomes environment. Each service gets the values it needs.
- `-v` becomes volumes. The db service mounts the project volume.
- `--network` is optional here. Compose connects the services automatically.

**Full saved reading** · [Lesson 09 · Read Compose one service at a time](../../references/saved-course/lessons/09.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../../phase-09-docker-security/lesson-12-secure-fastapi-project/README.md) · [Next lesson](../lesson-02-depends-on-and-startup-order/README.md)
