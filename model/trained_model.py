import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from xgboost import XGBClassifier
from sklearn.preprocessing import LabelEncoder

# ✅ Load datasets
crop_data = pd.read_csv("data/Crop_recommendation final.csv")
fertilizer_data = pd.read_csv("data/Fertilizer Prediction.csv")

# ------------------- CROP RECOMMENDATION -------------------

# ✅ Features and target for Crop Prediction
X_crop = crop_data.drop(columns=['label'])
y_crop = crop_data['label']

# ✅ Label Encoding for crop labels (to convert string labels to integers)
crop_label_encoder = LabelEncoder()
y_crop_encoded = crop_label_encoder.fit_transform(y_crop)

# ✅ Train-test split
X_train_crop, X_test_crop, y_train_crop, y_test_crop = train_test_split(X_crop, y_crop_encoded, test_size=0.2, random_state=42)

# ✅ Train KNN model for Crop Prediction
crop_knn = KNeighborsClassifier(n_neighbors=5)
crop_knn.fit(X_train_crop, y_train_crop)

# ✅ Train XGBoost model for Crop Prediction
crop_xgb = XGBClassifier()
crop_xgb.fit(X_train_crop, y_train_crop)

# ✅ Save crop models
with open("model/crop_model_knn.pkl", "wb") as f:
    pickle.dump(crop_knn, f)

with open("model/crop_model_xgb.pkl", "wb") as f:
    pickle.dump(crop_xgb, f)

print("✅ Crop models (KNN and XGBoost) trained and saved.")

# ------------------- FERTILIZER RECOMMENDATION -------------------

# ✅ Encode categorical features for fertilizer dataset
fertilizer_data['Soil Type'] = LabelEncoder().fit_transform(fertilizer_data['Soil Type'])
fertilizer_data['Crop Type'] = LabelEncoder().fit_transform(fertilizer_data['Crop Type'])

# ✅ Label Encoding for fertilizer labels (to convert string labels to integers)
fertilizer_label_encoder = LabelEncoder()
y_fertilizer_encoded = fertilizer_label_encoder.fit_transform(fertilizer_data['Fertilizer Name'])

# ✅ Features and target for Fertilizer Prediction
X_fertilizer = fertilizer_data.drop(columns=['Fertilizer Name'])
y_fertilizer = y_fertilizer_encoded

# ✅ Train-test split
X_train_fertilizer, X_test_fertilizer, y_train_fertilizer, y_test_fertilizer = train_test_split(X_fertilizer, y_fertilizer, test_size=0.2, random_state=42)

# ✅ Train KNN model for Fertilizer Prediction
fertilizer_knn = KNeighborsClassifier(n_neighbors=5)
fertilizer_knn.fit(X_train_fertilizer, y_train_fertilizer)

# ✅ Train XGBoost model for Fertilizer Prediction
fertilizer_xgb = XGBClassifier()
fertilizer_xgb.fit(X_train_fertilizer, y_train_fertilizer)

# ✅ Save fertilizer models
with open("model/fertilizer_model_knn.pkl", "wb") as f:
    pickle.dump(fertilizer_knn, f)

with open("model/fertilizer_model_xgb.pkl", "wb") as f:
    pickle.dump(fertilizer_xgb, f)

print("✅ Fertilizer models (KNN and XGBoost) trained and saved.")
