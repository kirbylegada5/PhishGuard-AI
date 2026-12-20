
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    accuracy_score
)

from preprocessing import load_dataset


def evaluate_model():
    print("PHISHGUARD AI - MODEL EVALUATION")
    print("----------------------------------")

    # Load dataset
    data = load_dataset()

    X = data["text"]
    y = data["label"]

    # Recreate the same test split used during training
    _, X_test, _, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    # Load trained model
    model = joblib.load("models/phishing_model.pkl")

    # Generate predictions
    predictions = model.predict(X_test)

    # Calculate accuracy
    accuracy = accuracy_score(y_test, predictions)

    # Generate confusion matrix
    cm = confusion_matrix(y_test, predictions, labels=[0, 1])

    print("\nACCURACY")
    print(f"{accuracy * 100:.2f}%")

    print("\nCONFUSION MATRIX")
    print("Rows = Actual labels")
    print("Columns = Predicted labels")
    print("\n                 Predicted 0   Predicted 1")
    print(f"Actual 0         {cm[0][0]:<14} {cm[0][1]}")
    print(f"Actual 1         {cm[1][0]:<14} {cm[1][1]}")

    print("\nCLASSIFICATION REPORT")
    print(classification_report(
        y_test,
        predictions,
        labels=[0, 1],
        zero_division=0
    ))

    print("Evaluation completed successfully!")


if __name__ == "__main__":
    evaluate_model()
