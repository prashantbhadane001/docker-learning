# 5.12 · ENV file and variable interpolation

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Alternative using env_file

```yaml
services:
  api:
    build: .
    ports:
      - "127.0.0.1:${APP_PORT}:8000"
    env_file:
      - .env
```

The first version sends just the three declared values. The second gives the API every variable in .env. If a name appears in both env_file and environment, the explicit environment entry takes priority.

**Try it** • Set APP_NAME to Navigator AI, MODEL_NAME to Gemini, TOP_K to 15 and APP_PORT to 8080. Apply with up -d. Check the response at port 8080. Finish with `docker compose down`.

**Full saved reading** · [Lesson 10 · Set configuration without changing code](../../references/saved-course/lessons/10.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-11-environment-variables/README.md) · [Next lesson](../lesson-13-depends-on/README.md)
