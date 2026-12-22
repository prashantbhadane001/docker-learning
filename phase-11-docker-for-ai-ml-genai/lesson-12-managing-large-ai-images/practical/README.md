# 11.12 · Managing large AI images

No standalone project recovered for this lesson.

Inspect which packages and model files dominate the image. Split training and inference requirements, exclude datasets and checkpoints, install dependencies before copying source and use CPU wheels for CPU-only services. Example Dockerfile instruction is RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu.

[Related saved reading and practice](../../../references/saved-course/lessons/16.md) · [Lesson](../README.md)
