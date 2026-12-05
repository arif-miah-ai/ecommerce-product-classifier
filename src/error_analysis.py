
from pathlib import Path

import pandas as pd
import joblib

from sklearn.metrics import accuracy_score


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

TEST_PATH = BASE_DIR / "dataset" / "test.csv"
MODEL_PATH = BASE_DIR / "models" / "product_classifier.joblib"


def analyze_errors():

    print("\n========== LOADING TEST DATA ==========")

    test_df = pd.read_csv(TEST_PATH)

    X_test = test_df["clean_text"]
    y_test = test_df["category"]

    print("Test samples:", len(test_df))

    # Load trained model
    model = joblib.load(MODEL_PATH)

    # Predict
    y_pred = model.predict(X_test)

    # Compare actual and predicted
    results = test_df.copy()

    results["predicted_category"] = y_pred

    # Find incorrect predictions
    errors = results[
        results["category"] != results["predicted_category"]
    ]

    accuracy = accuracy_score(y_test, y_pred)

    print("\n========== ERROR ANALYSIS ==========")

    print(f"Accuracy: {accuracy:.4f}")
    print("Total incorrect predictions:", len(errors))

    print("\nError distribution:")

    print(
        errors.groupby(
            ["category", "predicted_category"]
        ).size().sort_values(ascending=False)
    )

    print("\nSample incorrect predictions:")

    print(
        errors[
            ["category", "predicted_category", "clean_text"]
        ].head(10).to_string(index=False)
    )

    # Save error samples
    output_path = BASE_DIR / "dataset" / "prediction_errors.csv"

    errors.to_csv(output_path, index=False)

    print("\nError report saved to:", output_path)


if __name__ == "__main__":
    analyze_errors()
