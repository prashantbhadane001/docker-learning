# Advanced Docker

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/14.md)

Practice explaining this question in your own words.

**Extension lab** • Before optimizing, identify what takes space. A 5 GB image could contain training data, a compiler, cached downloads or a genuinely large model. Each has a different fix.

### Measure the trade-off

```powershell
Measure-Command { docker build -f Dockerfile.multi -t d14:runtime . }
docker image inspect d14:baseline d14:runtime --format '{{.Size}}'
docker history d14:runtime
```

Compare a first build, a warm repeat and a source-only change. Include the platform, Dockerfile, image size in bytes, build duration in seconds and import result. A warm build measures cache reuse. A smaller image mainly helps storage and distribution. Inference latency depends on the running model and hardware.

**Platform check** • Inspect the target architecture with `docker info --format '{{.Architecture}}'`. Test native Python extensions on the intended architecture. For a local single-target test where emulation is available, use `docker buildx build --platform linux/amd64 --load -t d14:amd64 .`. Emulation can be slower than a native builder.

**Independent task** • Remove the illustrative compiler when all dependencies provide compatible wheels. Compare both final images and justify the simpler option if the extra stage provides no benefit.
