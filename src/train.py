
from pathlib import Path

import pandas as pd
import joblib

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# =====================================
# PROJECT PATHS
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

TRAIN_PATH = BASE_DIR / "dataset" / "train.csv"
TEST_PATH = BASE_DIR / "dataset" / "test.csv"

MODEL_DIR = BASE_DIR / "models"
MODEL_PATH = MODEL_DIR / "product_classifier.joblib"


def train_model():

    # =====================================
    # 1. LOAD DATA
    # =====================================

    print("\n========== LOADING TRAINING DATA ==========")

    train_df = pd.read_csv(TRAIN_PATH)
    test_df = pd.read_csv(TEST_PATH)

    X_train = train_df["clean_text"]
    y_train = train_df["category"]

    X_test = test_df["clean_text"]
    y_test = test_df["category"]

    print("Training samples:", len(X_train))
    print("Testing samples:", len(X_test))

    # =====================================
    # 2. BUILD ML PIPELINE
    # =====================================

    print("\n========== BUILDING MODEL PIPELINE ==========")

    model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                max_features=30000,
                ngram_range=(1, 2),
                min_df=2,
                max_df=0.95,
                sublinear_tf=True
            )
        ),
        (
            "classifier",
            LinearSVC(
                C=1.0,
                random_state=42
            )
        )
    ])

    print(model)

    # =====================================
    # 3. TRAIN MODEL
    # =====================================

    print("\n========== MODEL TRAINING ==========")

    model.fit(X_train, y_train)

    print("Model training completed!")

    # =====================================
    # 4. MODEL EVALUATION
    # =====================================

    print("\n========== MODEL EVALUATION ==========")

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)

    print(f"\nAccuracy: {accuracy:.4f}")
    print(f"Accuracy percentage: {accuracy * 100:.2f}%")

    print("\nClassification Report:")

    print(
        classification_report(
            y_test,
            y_pred,
            zero_division=0
        )
    )

    print("\nConfusion Matrix:")

    print(
        confusion_matrix(
            y_test,
            y_pred
        )
    )

    # =====================================
    # 5. SAVE TRAINED MODEL
    # =====================================

    print("\n========== SAVING TRAINED MODEL ==========")

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(model, MODEL_PATH)

    print("Model saved successfully!")
    print("Model path:", MODEL_PATH)


if __name__ == "__main__":
    train_model()
