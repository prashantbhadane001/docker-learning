# Ollama and local llms

From this folder in PowerShell with Docker Desktop running in Linux container mode. Use only synthetic data.

CPU lab adapted for a client on your laptop. Allow disk space for a model download.

```powershell
docker compose up -d
docker compose exec ollama ollama pull llama3.2:1b
docker compose exec ollama ollama list
python -m pip install -r requirements.txt
python client.py
docker compose down
```
