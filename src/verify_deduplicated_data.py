
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR
    / "dataset"
    / "deduplicated_ecommerce.csv"
)


def verify_deduplicated_dataset():

    print("\n========== LOADING DATASET ==========")

    df = pd.read_csv(DATA_PATH)

    print("Dataset shape:", df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nCategory distribution:")
    print(df["category"].value_counts())

    print("\nDuplicate records:")
    print(
        df.duplicated(
            subset=["category", "text"]
        ).sum()
    )

    print("\nEmpty cleaned text:")
    print(
        (df["clean_text"].str.strip() == "").sum()
    )

    print("\n========== VERIFICATION RESULT ==========")

    if (
        not df.empty
        and df[["category", "text", "clean_text"]]
        .notnull().all().all()
        and df["clean_text"].str.strip().ne("").all()
        and not df.duplicated(
            subset=["category", "text"]
        ).any()
    ):
        print("SUCCESS: Deduplicated dataset verified!")
    else:
        print("WARNING: Dataset needs further inspection.")


if __name__ == "__main__":
    verify_deduplicated_dataset()
