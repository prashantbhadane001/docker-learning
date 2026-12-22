# 9.1 · Introduction to Docker security

No standalone project recovered for this lesson.

A RAG project may contain .env, AWS credentials, private PDFs and datasets. COPY . . can include them in the image when the build context contains them. Restrict the context and explicitly copy only application files. Audit the image before sharing it.

[Related saved reading and practice](../../../references/saved-course/lessons/15.md) · [Lesson](../README.md)
