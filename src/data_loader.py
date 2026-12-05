from pathlib import Path
import pandas as pd
    

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset path
DATA_PATH = BASE_DIR / "dataset" / "ecommerceDataset.csv"


def load_dataset():
    # Load dataset
    # Dataset has no header, so we define column names manually
    df = pd.read_csv(
        DATA_PATH,
        header=None,
        names=["category", "text"]
    )

    # Remove rows with missing text
    df = df.dropna(subset=["text"])

    # Reset index after removing rows
    df = df.reset_index(drop=True)

    print("\n========== DATASET INFO ==========")

    print(f"Dataset path: {DATA_PATH}")

    print(f"Dataset shape: {df.shape}")

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nMissing values:")
    print(df.isnull().sum())

    return df


if __name__ == "__main__":
    load_dataset()