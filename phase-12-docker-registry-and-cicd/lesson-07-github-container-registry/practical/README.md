# 12.7 · GitHub container registry

No standalone project recovered for this lesson.

Use lowercase repository names. A personal access token (classic) with appropriate package permission can authenticate interactive clients. The workflow can use GITHUB_TOKEN. Enter tokens at the prompt.

```powershell
docker login ghcr.io -u YOUR_GITHUB_USERNAME
docker build -t ghcr.io/prashant/ai-chatbot:1.0.0 .
docker push ghcr.io/prashant/ai-chatbot:1.0.0
docker pull ghcr.io/prashant/ai-chatbot:1.0.0
docker run -p 127.0.0.1:8000:8000 ghcr.io/prashant/ai-chatbot:1.0.0
```


[Related saved reading and practice](../../../references/saved-course/lessons/17.md) · [Lesson](../README.md)
