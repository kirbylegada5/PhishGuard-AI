
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

print("PHISHGUARD AI - 2008 SUBSET VALIDATION")
print("----------------------------------------")

# Load original dataset
df = pd.read_csv("dataset/phishing_emails.csv")

# Parse dates
df["parsed_date"] = pd.to_datetime(
    df["date"],
    errors="coerce",
    utc=True
)

# Keep only records from 2008
df = df[df["parsed_date"].dt.year == 2008].copy()

# Prepare text
df["subject"] = df["subject"].fillna("")
df["body"] = df["body"].fillna("")

df["text"] = (
    df["subject"].astype(str) + " " +
    df["body"].astype(str)
).str.strip()

# Remove empty text and exact duplicates
df = df[df["text"] != ""]
df = df.drop_duplicates(subset=["text"])

X = df["text"]
y = df["label"]

print("Records:", len(df))
print("\nLabel distribution:")
print(y.value_counts().sort_index())

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create a fresh model
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2),
        max_features=50000,
        min_df=2,
        sublinear_tf=True
    )),
    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced",
        random_state=42
    ))
])

print("\nTraining on 2008 records...")
model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)

print("\nACCURACY")
print(f"{accuracy_score(y_test, predictions) * 100:.2f}%")

print("\nCONFUSION MATRIX")
print(confusion_matrix(y_test, predictions, labels=[0, 1]))

print("\nCLASSIFICATION REPORT")
print(classification_report(
    y_test,
    predictions,
    labels=[0, 1],
    zero_division=0
))

print("2008 subset validation completed.")
