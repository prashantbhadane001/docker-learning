import os
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Secure AI Backend")

secret_path = Path("/run/secrets/api_key")

api_key = secret_path.read_text().strip()

if not api_key:
    raise RuntimeError("API key is missing")


class PredictionRequest(BaseModel):
    text: str


@app.get("/")
def home():
    return {
        "message": "AI backend is running",
        "environment": os.getenv("APP_ENV")
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/predict")
def predict(request: PredictionRequest):
    return {
        "input": request.text,
        "prediction": "Positive",
        "demo": True
    }
