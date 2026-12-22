import os
api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("MODEL_NAME")
print("Model:", model)
print("API key available:", bool(api_key))
