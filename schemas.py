"""Pydantic schemas for request and response models."""

from pydantic import BaseModel


class PredictionInput(BaseModel):
    """Input features for prediction."""

    feature1: float
    feature2: float
    feature3: float


class PredictionOutput(BaseModel):
    """Prediction response schema."""

    prediction: int

