import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

# ✅ Load Fertilizer dataset
data = pd.read_csv("data/Fertilizer Prediction.csv")  # ✅ Correct path


# ✅ Encode categorical columns if needed
if 'Soil Type' in data.columns:
    data['Soil Type'] = LabelEncoder().fit_transform(data['Soil Type'])

if 'Crop Type' in data.columns:
    data['Crop Type'] = LabelEncoder().fit_transform(data['Crop Type'])

# ✅ Define features (X) and target (y)
X = data.drop(columns=['Fertilizer Name'])  # Features: Soil Type, Crop Type, N, P, K
y = data['Fertilizer Name']  # Target: Fertilizer type

# ✅ Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ✅ Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# ✅ Save the trained model
with open("model/fertilizer_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("✅ Fertilizer model trained & saved successfully!")
