import pickle
import pandas as pd

# Load model
with open("../models/random_forest_model.pkl", "rb") as f:
    model = pickle.load(f)

# Load data
data = pd.read_csv("../dataset/url_phish.csv")
X = data.drop("label", axis=1)

# Test one sample
sample = X.iloc[0].values.reshape(1, -1)
result = model.predict(sample)

if result[0] == 1:
    print("Phishing URL ❌")
else:
    print("Legitimate URL ✅")
