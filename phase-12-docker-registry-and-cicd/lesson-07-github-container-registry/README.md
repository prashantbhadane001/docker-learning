# 12.7 · GitHub container registry

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

Use lowercase repository names. A personal access token (classic) with appropriate package permission can authenticate interactive clients. The workflow can use GITHUB_TOKEN. Enter tokens at the prompt.

```powershell
docker login ghcr.io -u YOUR_GITHUB_USERNAME
docker build -t ghcr.io/prashant/ai-chatbot:1.0.0 .
docker push ghcr.io/prashant/ai-chatbot:1.0.0
docker pull ghcr.io/prashant/ai-chatbot:1.0.0
docker run -p 127.0.0.1:8000:8000 ghcr.io/prashant/ai-chatbot:1.0.0
```


**Full saved reading** · [Lesson 17 · Registry and continuous integration](../../references/saved-course/lessons/17.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-06-public-vs-private-registry/README.md) · [Next lesson](../lesson-08-aws-ecr/README.md)
