
from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=3,
        description="Product description to classify"
    )


class PredictionResponse(BaseModel):
    predicted_category: str


class BatchPredictionRequest(BaseModel):
    texts: list[str] = Field(
        ...,
        min_length=1,
        description="List of product descriptions"
    )


class BatchPredictionResponse(BaseModel):
    predictions: list[PredictionResponse]
