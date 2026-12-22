from contextlib import asynccontextmanager
import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = joblib.load("/app/models/model.joblib")
    print("Model loaded successfully")
    yield

app = FastAPI(title="Docker ML API", lifespan=lifespan)

class PredictionInput(BaseModel):
    features: list[float] = Field(min_length=30, max_length=30)

@app.get("/")
def home():
    return {"message": "ML API is running"}

@app.get("/health")
def health():
    return {"status": "healthy", "model_loaded": app.state.model is not None}

@app.post("/predict")
def predict(data: PredictionInput):
    model = app.state.model
    prediction = model.predict([data.features])[0]
    probabilities = model.predict_proba([data.features])[0]
    return {"predicted_class": int(prediction), "probability": float(max(probabilities))}
