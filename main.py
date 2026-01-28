"""FastAPI application for ML classification prediction."""

import joblib
import numpy as np
from fastapi import FastAPI

from schemas import PredictionInput, PredictionOutput

app = FastAPI()

model = joblib.load("model.joblib")


@app.get("/")
def health_check():
    """Health check endpoint."""
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionOutput)
def predict(input_data: PredictionInput):
    """Return prediction for input features."""
    features = np.array(
        [[input_data.feature1, input_data.feature2, input_data.feature3]]
    )
    prediction = model.predict(features)[0]
    return {"prediction": int(prediction)}

