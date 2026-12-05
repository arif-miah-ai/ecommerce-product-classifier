
# Import functions from other modules
#from data_loader import load_dataset  # Load raw dataset
#from preprocessing import clean_text  # Clean text data
from src.data_loader import load_dataset
from src.preprocessing import clean_text

from pathlib import Path


# Dataset preparation function
def prepare_dataset(df):

    print("\n========== PREPARING DATASET ==========")

    # Apply text cleaning to every row
    df["clean_text"] = df["text"].apply(clean_text)

    # Remove rows where cleaned text is empty
    df = df[df["clean_text"].str.len() > 0]

    # Reset DataFrame index
    df = df.reset_index(drop=True)

    # Display original text
    print("\nOriginal text:")
    print(df.loc[0, "text"][:300])

    # Display cleaned text
    print("\nCleaned text:")
    print(df.loc[0, "clean_text"][:300])

    # Display dataset dimensions
    print("\nPrepared dataset shape:")
    print(df.shape)

    # Check missing values
    print("\nMissing values:")
    print(df[["category", "clean_text"]].isnull().sum())

    # Return prepared dataset
    return df


# Main execution guard
if __name__ == "__main__":

    # Load raw dataset
    df = load_dataset()

    # Prepare dataset
    df = prepare_dataset(df)
