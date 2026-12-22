# 12.4 · Login tag push pull

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

Replace prashant with your own namespace. A tag adds a reference to the same image ID. Authenticate interactively and publish only an image you intend to share.

```powershell
docker build -t ai-chatbot .
docker images
docker login -u prashant
docker tag ai-chatbot:latest prashant/ai-chatbot:1.0.0
docker images
docker push prashant/ai-chatbot:1.0.0
docker pull prashant/ai-chatbot:1.0.0
docker run -d -p 127.0.0.1:8000:8000 prashant/ai-chatbot:1.0.0
```


**Full saved reading** · [Lesson 17 · Registry and continuous integration](../../references/saved-course/lessons/17.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-03-docker-hub/README.md) · [Next lesson](../lesson-05-image-versioning/README.md)
