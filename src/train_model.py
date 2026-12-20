
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report

from preprocessing import load_dataset


def train_model():
    print("PHISHGUARD AI - MODEL TRAINING")
    print("----------------------------------")

    # Load preprocessed dataset
    data = load_dataset()

    X = data["text"]
    y = data["label"]

    # Split dataset into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    print("Training samples:", len(X_train))
    print("Testing samples:", len(X_test))

    # Create TF-IDF and Logistic Regression pipeline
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

    # Train the model
    print("\nTraining model...")
    model.fit(X_train, y_train)

    # Evaluate on the held-out test set
    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\nMODEL TRAINING RESULTS")
    print("----------------------------------")
    print(f"Accuracy: {accuracy * 100:.2f}%")

    print("\nClassification Report:")
    print(classification_report(y_test, predictions))

    # Save trained model
    os.makedirs("models", exist_ok=True)

    joblib.dump(model, "models/phishing_model.pkl")

    print("\nModel saved to models/phishing_model.pkl")
    print("Training completed successfully!")


if __name__ == "__main__":
    train_model()
