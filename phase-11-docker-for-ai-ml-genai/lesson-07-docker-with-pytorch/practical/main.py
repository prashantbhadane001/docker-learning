import torch
print("PyTorch version:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))
    device = "cuda"
else:
    device = "cpu"
print("Using device:", device)
tensor = torch.tensor([1.0, 2.0, 3.0], device=device)
print(tensor * 2)
