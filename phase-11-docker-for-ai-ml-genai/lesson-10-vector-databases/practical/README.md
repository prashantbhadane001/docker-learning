# Vector databases

From this folder in PowerShell with Docker Desktop running in Linux container mode. Use only synthetic data.



```powershell
docker run -d --name qdrant -p 127.0.0.1:6333:6333 -v qdrant_data:/qdrant/storage qdrant/qdrant
python -m pip install -r requirements.txt
python client.py
docker rm -f qdrant
```
A new empty instance returns an empty collection list. Removing the container keeps qdrant_data.
