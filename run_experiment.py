from pathlib import Path
from urllib.request import urlretrieve
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score, precision_recall_fscore_support,
    classification_report, confusion_matrix
)
from algorithm_1 import predict_car as predict_rule_system
from algorithm_2 import predict_car as predict_weighted_system

DATA_URL = (
    "https://archive.ics.uci.edu/ml/machine-learning-databases/car/car.data"
)
DATA_FILE = Path("car.data")
COLUMNS = ["buying", "maint", "doors", "persons", "lug_boot", "safety", "class"]
LABELS = ["unacc", "acc", "good", "vgood"]

def load_dataset():
    if not DATA_FILE.exists():
        print("Downloading the UCI Car Evaluation dataset...")
        urlretrieve(DATA_URL, DATA_FILE)

    data = pd.read_csv(DATA_FILE, header=None, names=COLUMNS)
    data = data.dropna()
    for column in COLUMNS:
        data[column] = data[column].astype(str).str.strip().str.lower()
    return data

def evaluate(name, y_true, y_pred):
    accuracy = accuracy_score(y_true, y_pred)
    precision, recall, f1, _ = precision_recall_fscore_support(
        y_true, y_pred, labels=LABELS, average="macro", zero_division=0
    )

    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)
    print(f"Accuracy:          {accuracy:.4f} ({accuracy * 100:.2f}%)")
    print(f"Macro precision:   {precision:.4f}")
    print(f"Macro recall:      {recall:.4f}")
    print(f"Macro F1-score:    {f1:.4f}")
    print("\nClassification report:")
    print(classification_report(
        y_true, y_pred, labels=LABELS, zero_division=0
    ))

    matrix = confusion_matrix(y_true, y_pred, labels=LABELS)
    matrix_df = pd.DataFrame(
        matrix,
        index=[f"Actual_{label}" for label in LABELS],
        columns=[f"Predicted_{label}" for label in LABELS]
    )
    print("Confusion matrix:")
    print(matrix_df)
    return {
        "Algorithm": name,
        "Accuracy": accuracy,
        "Macro_Precision": precision,
        "Macro_Recall": recall,
        "Macro_F1": f1
    }

def main():
    data = load_dataset()
    print("Dataset rows:", len(data))
    print("\nClass distribution:")
    print(data["class"].value_counts())

    # The split is used for a consistent evaluation set. The algorithms
    # themselves are fixed rules and do not learn from the training rows.
    train_data, test_data = train_test_split(
        data, test_size=0.30, random_state=42, stratify=data["class"]
    )
    print(f"\nTraining partition: {len(train_data)} rows")
    print(f"Test partition: {len(test_data)} rows")

    y_true = test_data["class"].tolist()
    predictions_1 = test_data.apply(predict_rule_system, axis=1).tolist()
    predictions_2 = test_data.apply(predict_weighted_system, axis=1).tolist()

    results = [
        evaluate("Algorithm 1 - Fixed Expert Rules", y_true, predictions_1),
        evaluate("Algorithm 2 - Weighted Rule Scoring", y_true, predictions_2)
    ]

    results_df = pd.DataFrame(results)
    results_df.to_csv("experiment_results.csv", index=False)

    output = test_data.copy()
    output["actual_class"] = y_true
    output["algorithm_1_prediction"] = predictions_1
    output["algorithm_2_prediction"] = predictions_2
    output.to_csv("test_predictions.csv", index=False)

    print("\nSaved: experiment_results.csv")
    print("Saved: test_predictions.csv")

if __name__ == "__main__":
    main()
