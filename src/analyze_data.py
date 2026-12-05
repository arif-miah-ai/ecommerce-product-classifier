
from src.data_loader import load_dataset


def analyze_categories(df):
    print("\n========== CATEGORY DISTRIBUTION ==========")

    category_counts = df["category"].value_counts()

    print(category_counts)

    print("\n========== CATEGORY PERCENTAGE ==========")

    category_percentage = (
        df["category"].value_counts(normalize=True) * 100
    )

    print(category_percentage.round(2))


def analyze_text(df):
    print("\n========== TEXT ANALYSIS ==========")

    # Character count
    df["char_count"] = df["text"].str.len()

    # Word count
    df["word_count"] = df["text"].str.split().str.len()

    print("\nCharacter Count:")
    print(df["char_count"].describe())

    print("\nWord Count:")
    print(df["word_count"].describe())

    print("\nAverage characters:", round(df["char_count"].mean(), 2))
    print("Average words:", round(df["word_count"].mean(), 2))

    print("\nLongest text:")
    print(df.loc[df["char_count"].idxmax(), "text"][:500])

    print("\nShortest text:")
    print(df.loc[df["char_count"].idxmin(), "text"])


if __name__ == "__main__":
    df = load_dataset()

    analyze_categories(df)

    analyze_text(df) 


    print("\n========== TOP 5 LONGEST TEXTS ==========")

    longest_texts = df.nlargest(5, "char_count")

    for index, row in longest_texts.iterrows():
        print("\nCategory:", row["category"])
        print("Characters:", row["char_count"])
        print("Words:", row["word_count"])
        print("Text:", row["text"][:300])
