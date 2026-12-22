# 7.11 · Run vs CMD vs ENTRYPOINT

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### RUN and CMD happen at different times

Building one image can install NumPy once. Ten containers starting from that image each run their own Python process. RUN can appear many times. The final CMD in a stage supplies the effective default. Using RUN to start a server can leave the build waiting forever.


Ask which Python version the app uses, which system tools it needs, which files must be present and how you normally launch it. Follow the order of the Phase 4 Dockerfile.

- **FROM and WORKDIR** choose the base and the directory for later operations.
- **COPY** brings in ordinary files. **ADD** can also extract supported local tar archives. Use COPY when plain copying is enough.
- **RUN** installs dependencies during the build. Starting Uvicorn here would keep the build occupied.
- **CMD** supplies the default startup command. The exec form uses a JSON array and avoids an extra shell.
- **ENTRYPOINT** sets the executable. With an exec-form entrypoint, arguments after the image replace CMD and are passed to that executable.
- **ARG** supplies a build input. **ENV** stores a default environment value for subsequent steps and containers. Keep credentials out of both.
- **USER** selects the account. Grant write access only to required directories.
- **EXPOSE** documents a port. Publish with `-p` or Compose ports.
- **HEALTHCHECK** runs a probe. Unhealthy status alone does not restart a process.

**Full saved reading** · [Lesson 13 · Write a Dockerfile from the startup command](../../references/saved-course/lessons/13.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-10-cmd-vs-entrypoint/README.md) · [Next lesson](../lesson-12-env/README.md)
