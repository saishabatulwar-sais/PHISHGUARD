import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

from feature_extraction import extract_features, FEATURE_NAMES


# Step 1: Load processed dataset

df = pd.read_csv(
    "dataset/processed_phishing_data.csv"
)

df = df.dropna(subset=["URL", "label"])

df["label"] = pd.to_numeric(
    df["label"], errors="coerce"
)

df = df.dropna(subset=["label"])

df["label"] = df["label"].astype(int)

df = df[df["label"].isin([0, 1])]


# Step 2: Extract URL features

print("Extracting URL features...")

X = []

valid_indices = []

for index, url in df["URL"].items():

    try:
        X.append(extract_features(url))
        valid_indices.append(index)

    except ValueError:
        continue

X = pd.DataFrame(
    X,
    columns=FEATURE_NAMES
)

y = df.loc[valid_indices, "label"]

print("Feature Extraction Completed!")
print("Features:", X.shape)


# Step 3: Split dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# Step 4: Initialize models

models = {

    "Logistic Regression": LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    ),

    "Decision Tree": DecisionTreeClassifier(
        random_state=42,
        class_weight="balanced"
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=150,
        random_state=42,
        class_weight="balanced",
        n_jobs=-1
    )
}


# Step 5: Train and evaluate

best_model = None
best_score = -1
best_name = ""

for name, model in models.items():

    print("\nTraining:", name)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    precision = precision_score(
        y_test,
        predictions,
        pos_label=0,
        zero_division=0
    )

    recall = recall_score(
        y_test,
        predictions,
        pos_label=0,
        zero_division=0
    )

    f1 = f1_score(
        y_test,
        predictions,
        pos_label=0,
        zero_division=0
    )

    print("Accuracy:", accuracy)
    print("Phishing Precision:", precision)
    print("Phishing Recall:", recall)
    print("Phishing F1 Score:", f1)

    if f1 > best_score:
        best_score = f1
        best_model = model
        best_name = name


# Step 6: Final evaluation

print("\nBest Model:", best_name)

final_predictions = best_model.predict(X_test)

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        final_predictions,
        target_names=["Phishing", "Legitimate"],
        zero_division=0
    )
)

print("\nConfusion Matrix:")

print(confusion_matrix(y_test, final_predictions))


# Step 7: Save model

joblib.dump(
    {
        "model": best_model,
        "feature_names": FEATURE_NAMES,
        "model_name": best_name
    },
    "models/phishing_model.pkl"
)

print("\nModel saved successfully!")

print("Training Completed!")