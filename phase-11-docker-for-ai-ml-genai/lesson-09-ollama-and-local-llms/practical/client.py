import requests
response = requests.post(
    "http://localhost:11434/api/generate",
    json={"model":"llama3.2:1b","prompt":"What is Docker?","stream":False},
    timeout=120
)
response.raise_for_status()
print(response.json()["response"])
