
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = BASE_DIR / "dataset" / "cleaned_ecommerce.csv"
OUTPUT_PATH = BASE_DIR / "dataset" / "deduplicated_ecommerce.csv"


def remove_duplicates():

    print("\n========== LOADING DATASET ==========")

    df = pd.read_csv(INPUT_PATH)

    print("Original dataset shape:", df.shape)

    # Remove exact duplicate records
    df_cleaned = df.drop_duplicates(
        subset=["category", "text"],
        keep="first"
    )

    df_cleaned = df_cleaned.reset_index(drop=True)

    print("\n========== DUPLICATE REMOVAL ==========")

    print("Before removal:", len(df))
    print("After removal:", len(df_cleaned))
    print("Removed records:", len(df) - len(df_cleaned))

    # Check remaining duplicates
    remaining_duplicates = df_cleaned.duplicated(
        subset=["category", "text"]
    ).sum()

    print("\nRemaining duplicates:", remaining_duplicates)

    # Category distribution
    print("\n========== CATEGORY DISTRIBUTION ==========")

    print(df_cleaned["category"].value_counts())

    # Save new dataset
    df_cleaned.to_csv(OUTPUT_PATH, index=False)

    print("\n========== DATASET SAVING ==========")

    print("Deduplicated dataset saved successfully!")
    print("Saved path:", OUTPUT_PATH)


if __name__ == "__main__":
    remove_duplicates()
