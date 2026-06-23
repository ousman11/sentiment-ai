from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    text: str = Field(..., min_length=1, examples=["Excellent produit"])


class PredictionResponse(BaseModel):
    label: str
    score: float = Field(..., ge=0.0, le=1.0)
