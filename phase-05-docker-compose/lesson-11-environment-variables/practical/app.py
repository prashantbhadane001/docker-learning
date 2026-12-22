import os
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "application": os.getenv("APP_NAME"),
        "model": os.getenv("MODEL_NAME"),
        "top_k": int(os.getenv("TOP_K", "5"))
    }
