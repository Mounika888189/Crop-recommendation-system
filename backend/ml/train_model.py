from pathlib import Path
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Get project root
BASE_DIR = Path(__file__).resolve().parents[2]

# Load dataset
dataset_path = BASE_DIR / "dataset" / "crop_recommendation.csv"
df = pd.read_csv(dataset_path)

# Features and target
X = df.drop("label", axis=1)
y = df["label"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print(f"Accuracy: {accuracy * 100:.2f}%")

# Save model
model_dir = BASE_DIR / "model"
model_dir.mkdir(exist_ok=True)

model_path = model_dir / "crop_model.pkl"
joblib.dump(model, model_path)

print(f"Model saved to:\n{model_path}")