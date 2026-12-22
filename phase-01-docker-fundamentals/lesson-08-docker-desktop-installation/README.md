# 1.8 · Docker desktop installation

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Inspect the engine

```powershell
docker context ls
docker context show
docker version
docker info --format '{{.DefaultRuntime}}'
docker info --format '{{.KernelVersion}}'
docker info --format '{{.NCPU}}'
docker info --format '{{.OperatingSystem}}'
```

The CLI may report Windows while the server reports Linux. A typical runtime chain is dockerd, containerd, shim and runc. OCI defines common runtime conventions. The shim keeps track of the running process and its exit status after runc finishes launching it.


PowerShell launches the Docker CLI. The CLI sends API requests to the engine selected by the active context. The daemon coordinates images, networks and volumes. In a typical Linux setup, containerd manages execution, a shim supervises the process and runc sets up the isolated process through the kernel.

**Full saved reading** · [Lesson 03 · Follow a Docker command](../../references/saved-course/lessons/03.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-07-docker-engine-and-daemon/README.md) · [Next lesson](../lesson-09-wsl-and-linux-containers/README.md)
