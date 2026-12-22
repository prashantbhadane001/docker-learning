# 12.4 · Login tag push pull

No standalone project recovered for this lesson.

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


[Related saved reading and practice](../../../references/saved-course/lessons/17.md) · [Lesson](../README.md)
