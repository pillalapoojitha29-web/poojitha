# src/train_model.py
import os
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# -----------------------------
# 1. Load your dataset
# -----------------------------
# Example dummy dataset with the 9 features your GUI expects.
# Replace this with your real dataset if you have one.
data = pd.DataFrame({
    "permissions_count": [12, 4, 8, 20, 6, 9, 15, 7],
    "activities_count": [3, 1, 2, 4, 2, 3, 4, 2],
    "services_count": [2, 0, 1, 5, 1, 2, 3, 1],
    "receivers_count": [1, 0, 2, 3, 1, 2, 2, 1],
    "providers_count": [0, 0, 1, 2, 1, 0, 1, 0],
    "dangerous_permissions_count": [5, 0, 1, 8, 2, 3, 7, 1],
    "number_of_strings": [100, 30, 80, 200, 50, 120, 250, 40],
    "package_name_length": [15, 10, 12, 20, 11, 16, 22, 9],
    "has_network_permission": [1, 0, 1, 1, 0, 1, 1, 0],
    "label": [1, 0, 0, 1, 0, 0, 1, 0]  # 1 = malware, 0 = benign
})

X = data.drop("label", axis=1)
y = data["label"]

# -----------------------------
# 2. Train a RandomForest model
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# -----------------------------
# 3. Evaluate (optional)
# -----------------------------
preds = model.predict(X_test)
print(f"✅ Training complete. Accuracy: {accuracy_score(y_test, preds):.2f}")

# -----------------------------
# 4. Save the model
# -----------------------------
models_dir = os.path.join(os.path.dirname(__file__), "../models")
os.makedirs(models_dir, exist_ok=True)
model_path = os.path.join(models_dir, "rf_model.joblib")

joblib.dump(model, model_path)
print(f"✅ Model saved to: {model_path}")