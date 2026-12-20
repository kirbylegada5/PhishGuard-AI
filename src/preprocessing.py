
import pandas as pd


def load_dataset(file_path="dataset/phishing_emails.csv"):
    """Load the phishing email dataset."""
    df = pd.read_csv(file_path)

    # Keep only the columns needed for text classification
    df = df[["subject", "body", "label"]].copy()

    # Handle missing subjects
    df["subject"] = df["subject"].fillna("")

    # Handle missing email bodies
    df["body"] = df["body"].fillna("")

    # Combine subject and body into one text feature
    df["text"] = (
        df["subject"].astype(str) + " " +
        df["body"].astype(str)
    )

    # Remove unnecessary whitespace
    df["text"] = df["text"].str.strip()

    # Validate labels
    df = df[df["label"].isin([0, 1])]

    # Remove empty email text
    df = df[df["text"] != ""]

    # Remove exact duplicate email texts
    df = df.drop_duplicates(subset=["text"]).reset_index(drop=True)

    return df[["text", "label"]]


if __name__ == "__main__":
    data = load_dataset()

    print("PHISHGUARD AI - DATA PREPROCESSING")
    print("----------------------------------")
    print("Processed dataset shape:", data.shape)
    print("\nLabel distribution:")
    print(data["label"].value_counts().sort_index())
    print("\nMissing values:")
    print(data.isnull().sum())
    print("\nSample processed email:")
    print(data["text"].iloc[0][:500])
