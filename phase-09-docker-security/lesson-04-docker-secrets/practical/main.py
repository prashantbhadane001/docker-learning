from pathlib import Path
api_key = Path("/run/secrets/openai_key").read_text().strip()
print("API key available:", bool(api_key))
