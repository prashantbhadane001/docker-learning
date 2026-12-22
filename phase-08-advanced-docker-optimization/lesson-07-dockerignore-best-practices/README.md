# 8.7 · Dockerignore best practices

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Keep the build context small

```text
.venv/
venv/
__pycache__/
*.pyc
.git/
.env
.env.*
*.pem
*.key
.vscode/
.idea/
logs/
*.log
.pytest_cache/
.ipynb_checkpoints/
uploads/
```

Place those patterns in .dockerignore. Git has its own .gitignore. Exclude models and datasets only when the runtime receives them another way. Copying a 2 GB training file in one layer and deleting it in the next still leaves the earlier bytes in the image.

**Full saved reading** · [Lesson 05 · Layers, build cache and versioning](../../references/saved-course/lessons/05.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-06-alpine-vs-slim-vs-standard/README.md) · [Next lesson](../lesson-08-multi-platform-amd64-arm64/README.md)
