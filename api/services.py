
from pathlib import Path
import joblib

from src.preprocessing import clean_text


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Trained model path
MODEL_PATH = BASE_DIR / "models" / "product_classifier.joblib"


# Load model once when this module is imported
model = joblib.load(MODEL_PATH)


# Single product prediction
def predict_product_category(text: str) -> str:

    cleaned_text = clean_text(text)

    if not cleaned_text:
        raise ValueError(
            "Product description must contain meaningful text."
        )

    prediction = model.predict([cleaned_text])

    return str(prediction[0])


# Multiple product predictions
def predict_multiple_products(texts: list[str]) -> list[str]:

    cleaned_texts = [clean_text(text) for text in texts]

    if any(not text for text in cleaned_texts):
        raise ValueError(
            "All product descriptions must contain meaningful text."
        )

    predictions = model.predict(cleaned_texts)

    return [str(category) for category in predictions]
