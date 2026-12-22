# 1.5 · Virtual environment vs Docker

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Explore venv from Windows

In a fresh folder, compare the interpreter before and after activation.

```powershell
python -c "import sys, platform; print(sys.executable, platform.system())"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -c "import sys, platform; print(sys.executable, platform.system())"
python -m pip --version
deactivate
docker run --rm python:3.11-slim python -c "import sys, platform; print(sys.executable, platform.system())"
```

Activation changes PATH so this shell finds the project's Python first. Windows stays Windows. In a Linux container the result generally includes /usr/local/bin/python and Linux. If activation is restricted, call `.\.venv\Scripts\python.exe` directly.

| Item in .venv | Purpose |
|---|---|
| Scripts | Executables and activation scripts |
| Lib/site-packages | Project-specific Python packages |
| pyvenv.cfg | Information about the Python installation |

Never copy a Windows .venv into a Linux image. Executable formats, paths and compiled extensions can differ. Reinstall from a dependency file inside the image.

**Full saved reading** · [Lesson 02 · Choose the right isolation](../../references/saved-course/lessons/02.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-04-virtual-machines-vs-containers/README.md) · [Next lesson](../lesson-06-docker-architecture/README.md)
