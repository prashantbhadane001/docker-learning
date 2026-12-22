# 1.2 · Why Docker is needed

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Start with the workflow you already know

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app:app --reload
```

These are typical steps in an existing FastAPI project. For the Docker exercise below, there is no project to install. Docker supplies the interpreter.

**Full saved reading** · [Lesson 01 · Why Docker exists](../../references/saved-course/lessons/01.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-01-what-is-docker/README.md) · [Next lesson](../lesson-03-problems-before-docker/README.md)
