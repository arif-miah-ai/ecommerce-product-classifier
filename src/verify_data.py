
from pathlib import Path
import pandas as pd


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Cleaned dataset path
DATA_PATH = BASE_DIR / "dataset" / "cleaned_ecommerce.csv"


def verify_dataset():

    print("\n========== LOADING CLEANED DATASET ==========")

    # Check whether file exists
    if not DATA_PATH.exists():
        print("Error: Cleaned dataset file not found!")
        return

    # Load cleaned CSV
    df = pd.read_csv(DATA_PATH)

    print("\n========== DATASET INFORMATION ==========")

    # Dataset shape
    print("Dataset shape:", df.shape)

    # Column names
    print("\nColumns:")
    print(df.columns.tolist())

    # First 5 rows
    print("\nFirst 5 rows:")
    print(df.head())

    # Missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    # Category distribution
    print("\nCategory distribution:")
    print(df["category"].value_counts())

    # Check empty cleaned text
    print("\nEmpty cleaned text:")
    print((df["clean_text"].str.strip() == "").sum())

    # Check duplicate rows
    print("\nDuplicate rows:", df.duplicated().sum())

    # Final verification
    print("\n========== VERIFICATION RESULT ==========")

    if (
        not df.empty
        and df[["category", "text", "clean_text"]].notnull().all().all()
        and (df["clean_text"].str.strip() != "").all()
    ):
        print("SUCCESS: Cleaned dataset loaded and verified!")
    else:
        print("WARNING: Dataset needs further inspection.")

    # Duplicate analysis
    print("\n========== DUPLICATE ANALYSIS ==========")

    # Duplicate rows by category
    print("\nDuplicate rows by category:")

    duplicate_rows = df[df.duplicated(keep=False)]

    print(duplicate_rows["category"].value_counts())

    # Same cleaned text with different categories
    print("\nSame cleaned text with different categories:")

    category_per_text = (
        df.groupby("clean_text")["category"].nunique()
    )

    conflicting_texts = category_per_text[
        category_per_text > 1
    ]

    print("Conflicting cleaned texts:", len(conflicting_texts))

    # Display conflicting records
    print("\n========== CONFLICTING RECORD DETAILS ==========")

    conflicting_records = df[
        df["clean_text"].isin(conflicting_texts.index)
    ]

    for text, group in conflicting_records.groupby("clean_text"):

        print("\nConflicting text:")
        print(text[:300])

        print("\nCategories:")
        print(group["category"].value_counts())

        print("\nOriginal product descriptions:")

        for original_text in group["text"].unique():
            print("-", original_text[:200])

    # Exact duplicate records
    print("\n========== EXACT DUPLICATE ANALYSIS ==========")

    exact_duplicates = df.duplicated(
        subset=["category", "text"]
    ).sum()

    print("Exact duplicates:", exact_duplicates)

    # Same original text with different categories
    original_text_conflicts = (
        df.groupby("text")["category"].nunique() > 1
    ).sum()

    print(
        "Original text conflicts:",
        original_text_conflicts
    )


if __name__ == "__main__":
    verify_dataset()
