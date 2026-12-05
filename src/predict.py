
from pathlib import Path
import joblib

from src.preprocessing import clean_text


# Project path
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "product_classifier.joblib"


# Load trained pipeline
model = joblib.load(MODEL_PATH)


def predict_category(text):

    # Step 1: Preprocess raw text
    cleaned_text = clean_text(text)

    # Step 2: Predict category
    prediction = model.predict([cleaned_text])

    return prediction[0]



if __name__ == "__main__":

    products = [
        "Samsung Galaxy smartphone with 128GB storage and 5G connectivity",

        "The Complete Python Programming Guide book for beginners",

        "Men cotton casual shirt with slim fit design",

        "Wooden dining table for home and office",

        "Wireless Bluetooth headphones with noise cancellation",

        "Modern kitchen storage cabinet"
    ]

    print("\n========== MULTIPLE PRODUCT PREDICTIONS ==========")

    for product in products:

        result = predict_category(product)

        print("\nProduct:", product)
        print("Predicted Category:", result)
