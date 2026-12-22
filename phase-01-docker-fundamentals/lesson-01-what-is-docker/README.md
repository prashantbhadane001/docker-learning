# 1.1 · What is Docker

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

# Lesson 01 · Why Docker exists

**What problem does Docker solve?**

Your prediction API works on Windows with Python 3.11 and a model trained using scikit-learn 1.5.2. Your teammate has Python 3.12 and different package versions. A Linux server has no Python at all. Sending the source code leaves each person to reconstruct the environment.

A requirements file helps pip choose packages. The interpreter, operating system tools, external credentials, model weights and network services need their own plan. Docker lets you describe a consistent environment once, build it into an image and run the same image on compatible machines.

**Full saved reading** · [Lesson 01 · Why Docker exists](../../references/saved-course/lessons/01.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Next lesson](../lesson-02-why-docker-is-needed/README.md)
