
from fastapi import FastAPI, HTTPException

from api.schemas import (
    PredictionRequest,
    PredictionResponse,
    BatchPredictionRequest,
    BatchPredictionResponse
)

from api.services import (
    predict_product_category,
    predict_multiple_products
)


# ==========================================
# CREATE FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="Ecommerce Product Classification API",
    description="API for predicting ecommerce product categories using Machine Learning",
    version="1.0.0"
)


# ==========================================
# HOME ENDPOINT
# ==========================================

@app.get("/")
def home():

    return {
        "message": "Welcome to Ecommerce Product Classification API",
        "status": "running"
    }


# ==========================================
# HEALTH CHECK ENDPOINT
# ==========================================

@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


# ==========================================
# SINGLE PRODUCT PREDICTION
# ==========================================

@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):

    try:

        category = predict_product_category(request.text)

        return PredictionResponse(
            predicted_category=category
        )

    except ValueError as error:

        raise HTTPException(
            status_code=422,
            detail=str(error)
        )


# ==========================================
# BATCH PRODUCT PREDICTION
# ==========================================

@app.post(
    "/predict/batch",
    response_model=BatchPredictionResponse
)
def predict_batch(request: BatchPredictionRequest):

    try:

        categories = predict_multiple_products(request.texts)

        results = [
            PredictionResponse(
                predicted_category=category
            )
            for category in categories
        ]

        return BatchPredictionResponse(
            predictions=results
        )

    except ValueError as error:

        raise HTTPException(
            status_code=422,
            detail=str(error)
        )
