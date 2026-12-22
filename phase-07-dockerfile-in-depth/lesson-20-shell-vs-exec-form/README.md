# 7.20 · Shell vs exec form

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Shell form and exec form

```dockerfile
CMD python app.py
```

Shell form uses a shell, which can expand variables and interpret operators. An intermediate shell can complicate signal delivery. The following exec form launches Python directly. Each argument is a separate JSON string. To use TOP_K here, read os.environ in Python.

```dockerfile
CMD ["python", "app.py"]
```

**Full saved reading** · [Lesson 13 · Write a Dockerfile from the startup command](../../references/saved-course/lessons/13.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-19-healthcheck/README.md) · [Next lesson](../lesson-21-build-context/README.md)
