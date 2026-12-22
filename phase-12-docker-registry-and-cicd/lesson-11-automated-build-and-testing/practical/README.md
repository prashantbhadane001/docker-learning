# Automated build and testing

From this folder in PowerShell with Docker Desktop running in Linux container mode. Use only synthetic data.

Run in a separate GitHub repository with the practical folder as root. Introduce a 500 response on a branch and inspect the failed health check.

```powershell
docker build -t ai-backend:test .
docker run --rm -p 127.0.0.1:8000:8000 ai-backend:test
```
