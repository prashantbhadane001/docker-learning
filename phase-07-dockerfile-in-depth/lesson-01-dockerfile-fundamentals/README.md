# 7.1 · Dockerfile fundamentals

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Translate your normal development steps

If you can start the application from a clean Python environment, you already know most of the Dockerfile. Separate setup operations from the one command that should keep running.

| Local step | Dockerfile choice |
|---|---|
| Select Python 3.11 | FROM python:3.11-slim |
| Change to application directory | WORKDIR /app |
| Bring in the dependency list | COPY requirements.txt . |
| Install packages | RUN pip install --no-cache-dir -r requirements.txt |
| Bring in Python code | COPY app.py . |
| Start the process | CMD ["python", "app.py"] |

**Full saved reading** · [Lesson 13 · Write a Dockerfile from the startup command](../../references/saved-course/lessons/13.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../../phase-06-docker-debugging/lesson-16-real-world-debugging-practical/README.md) · [Next lesson](../lesson-02-from/README.md)
