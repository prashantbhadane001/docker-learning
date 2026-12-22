# 1.9 · WSL and linux containers

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Two kernel features in practice

Namespaces give the process its own view of resources such as hostnames, process IDs and network interfaces. Cgroups track usage and can cap it. This command sets an upper bound equivalent to one CPU and 512 MiB of memory.

```powershell
docker run --rm --memory=512m --cpus=1 python:3.11-slim python -c "import platform; print(platform.system(), platform.python_version(), platform.release(), platform.machine())"
```

**Full saved reading** · [Lesson 02 · Choose the right isolation](../../references/saved-course/lessons/02.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-08-docker-desktop-installation/README.md) · [Next lesson](../lesson-10-first-docker-container/README.md)
