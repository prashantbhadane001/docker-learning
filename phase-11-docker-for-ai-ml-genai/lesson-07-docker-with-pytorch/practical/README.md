# Docker with PyTorch

From this folder in PowerShell with Docker Desktop running in Linux container mode. Use only synthetic data.



```powershell
docker build -t pytorch-demo .
docker run --rm pytorch-demo
```
Expected values are 2, 4 and 6. On a compatible NVIDIA setup repeat with GPU access.

```powershell
docker run --rm --gpus all pytorch-demo
```
