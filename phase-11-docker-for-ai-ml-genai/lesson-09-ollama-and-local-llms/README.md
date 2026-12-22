# 11.9 · Ollama and local llms

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

Ollama listens on 11434. A laptop client uses localhost. A Compose backend uses http://ollama:11434. Starting the service does not install a model. Choose one of the CPU or GPU runs, never both with the same name.

```powershell
docker run -d --name ollama -p 127.0.0.1:11434:11434 -v ollama:/root/.ollama ollama/ollama
docker exec -it ollama ollama pull llama3.2:1b
docker exec -it ollama ollama run llama3.2:1b
docker exec ollama ollama list
```


**Full saved reading** · [Lesson 16 · Package an ML workload](../../references/saved-course/lessons/16.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-08-docker-with-huggingface/README.md) · [Next lesson](../lesson-10-vector-databases/README.md)
