
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split


# Project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset path
DATA_PATH = (
    BASE_DIR
    / "dataset"
    / "deduplicated_ecommerce.csv"
)


def split_dataset():

    print("\n========== LOADING DATASET ==========")

    df = pd.read_csv(DATA_PATH)

    print("Dataset shape:", df.shape)

    # Input features and target labels
    X = df["clean_text"]
    y = df["category"]

    print("\n========== SPLITTING DATASET ==========")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    # Display dataset sizes
    print("\nTraining samples:", len(X_train))
    print("Testing samples:", len(X_test))

    print("\n========== TRAINING CATEGORY DISTRIBUTION ==========")

    print(y_train.value_counts())

    print("\n========== TESTING CATEGORY DISTRIBUTION ==========")

    print(y_test.value_counts())

    # Save split datasets
    train_df = pd.DataFrame({
        "clean_text": X_train,
        "category": y_train
    })

    test_df = pd.DataFrame({
        "clean_text": X_test,
        "category": y_test
    })

    train_df.to_csv(
        BASE_DIR / "dataset" / "train.csv",
        index=False
    )

    test_df.to_csv(
        BASE_DIR / "dataset" / "test.csv",
        index=False
    )

    print("\n========== SAVING DATA ==========")

    print("Training data saved successfully!")
    print("Testing data saved successfully!")


if __name__ == "__main__":
    split_dataset()
