import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="ML CI/CD API")
model = joblib.load("model.joblib")

class PredictionInput(BaseModel):
    features: list[float] = Field(min_length=4, max_length=4)

@app.get("/")
def home():
    return {"message": "ML API is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/predict")
def predict(data: PredictionInput):
    prediction = model.predict([data.features])[0]
    return {"prediction": int(prediction)}
