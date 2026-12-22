# 7.19 · HEALTHCHECK

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### EXPOSE, USER and HEALTHCHECK

```dockerfile
RUN useradd --create-home appuser
USER appuser
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --retries=3 CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health',timeout=3)"
```

This fragment assumes a Debian-based image with useradd and the Lesson 08 health endpoint. Inside that same container, checking loopback is correct. Docker marks consecutive failures unhealthy. Decide separately how a supervisor should respond.

**Full saved reading** · [Lesson 13 · Write a Dockerfile from the startup command](../../references/saved-course/lessons/13.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-18-label/README.md) · [Next lesson](../lesson-20-shell-vs-exec-form/README.md)
