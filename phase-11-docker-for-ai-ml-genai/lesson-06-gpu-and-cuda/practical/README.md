# 11.6 · GPU and CUDA

Configuration or code excerpt. Substitute local dependencies before use.

- [compose.yaml](compose.yaml)

GPU access requires compatible hardware, driver and container integration. On Windows use an updated WSL 2 backend and NVIDIA driver. CUDA runtime libraries can ship inside the image. Check host visibility before checking Docker.

```powershell
nvidia-smi
wsl --update
docker run --rm --gpus all nvidia/cuda:12.4.1-base-ubuntu22.04 nvidia-smi
```


[Related saved reading and practice](../../../references/saved-course/lessons/16.md) · [Lesson](../README.md)
