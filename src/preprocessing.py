import re
import string


def clean_text(text: str) -> str:
    """
    Clean product description text.
    """

    # Convert to string
    text = str(text)

    # Convert to lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r"http\S+|www\S+|https\S+", " ", text)

    # Remove HTML tags
    text = re.sub(r"<.*?>", " ", text)

    # Remove punctuation
    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    # Remove numbers
    text = re.sub(r"\d+", " ", text)

    # Remove extra whitespace
    text = re.sub(r"\s+", " ", text).strip()

    return text


if __name__ == "__main__":

    sample_text = """
    Samsung Galaxy S24!!! 5G Smartphone.
    Visit https://example.com for more information.
    """

    cleaned_text = clean_text(sample_text)

    print("\n========== TEXT PREPROCESSING ==========")

    print("\nOriginal text:")
    print(sample_text)

    print("\nCleaned text:")
    print(cleaned_text) 