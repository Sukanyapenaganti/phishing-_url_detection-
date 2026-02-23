import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pickle

print("📂 Loading dataset...")


# Load dataset
data = pd.read_csv("PhishingData.csv")

print("📊 Dataset shape:", data.shape)
print("📊 Columns:", data.columns)

# Last column is the label (Result)
X = data.iloc[:, :-1]   # all feature columns
y = data.iloc[:, -1]    # label column

# Convert labels: -1 -> 1 (phishing), 1 -> 0 (legitimate)
y = y.map(lambda x: 1 if x == -1 else 0)

print("✂ Splitting data...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("🤖 Training RandomForest model...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print("📊 Evaluating model...")
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)

print(f"✅ Model Accuracy: {acc*100:.2f}%")

# Save model
with open("phishing_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("💾 Model saved successfully!")
