# 11.6 · GPU and CUDA

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

GPU access requires compatible hardware, driver and container integration. On Windows use an updated WSL 2 backend and NVIDIA driver. CUDA runtime libraries can ship inside the image. Check host visibility before checking Docker.

```powershell
nvidia-smi
wsl --update
docker run --rm --gpus all nvidia/cuda:12.4.1-base-ubuntu22.04 nvidia-smi
```


**Full saved reading** · [Lesson 16 · Package an ML workload](../../references/saved-course/lessons/16.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-05-serving-models-with-fastapi/README.md) · [Next lesson](../lesson-07-docker-with-pytorch/README.md)
