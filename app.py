import streamlit as st
import pickle
import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder

# ✅ Load datasets to correctly fit label encoders
crop_data = pd.read_csv("data/Crop_recommendation final.csv")
fertilizer_data = pd.read_csv("data/Fertilizer Prediction.csv")

# ✅ Load trained models
# Crop models
crop_model_rf = pickle.load(open("model/crop_recommendation.pkl", "rb"))  # Random Forest
crop_model_knn = pickle.load(open("model/crop_model_knn.pkl", "rb"))       # KNN
crop_model_xgb = pickle.load(open("model/crop_model_xgb.pkl", "rb"))       # XGBoost

# Fertilizer models
fertilizer_model_rf = pickle.load(open("model/fertilizer_model.pkl", "rb"))  # Random Forest
fertilizer_model_knn = pickle.load(open("model/fertilizer_model_knn.pkl", "rb"))  # KNN
fertilizer_model_xgb = pickle.load(open("model/fertilizer_model_xgb.pkl", "rb"))  # XGBoost

# ✅ Prepare LabelEncoders correctly
soil_encoder = LabelEncoder()
crop_encoder = LabelEncoder()
fertilizer_encoder = LabelEncoder()

soil_encoder.classes_ = np.array(["Black", "Clayey", "Loamy", "Red", "Sandy"])  # Fixed soil types
crop_encoder.fit(crop_data['label'])  # Learn all crops from dataset
fertilizer_encoder.fit(fertilizer_data['Fertilizer Name'])  # Learn all fertilizers from dataset

# ✅ Streamlit App
st.title("🌱 Smart Agriculture Assistant")
st.write("Choose a prediction option below:")

# Sidebar for navigation
option = st.sidebar.radio("Select Prediction Type", ["Crop Recommendation", "Fertilizer Recommendation"])

# 🌾 Crop Recommendation
if option == "Crop Recommendation":
    st.header("🌾 Crop Recommendation System")
    st.write("Enter the soil and climate parameters:")

    # Input fields for Crop Prediction
    nitrogen = st.number_input("Nitrogen (N)", min_value=0, max_value=300, step=1)
    phosphorus = st.number_input("Phosphorus (P)", min_value=0, max_value=300, step=1)
    potassium = st.number_input("Potassium (K)", min_value=0, max_value=300, step=1)
    temperature = st.number_input("Temperature (°C)", min_value=0.0, max_value=50.0, step=0.1)
    humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, step=0.1)
    ph = st.number_input("pH Level", min_value=0.0, max_value=14.0, step=0.1)
    rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=500.0, step=0.1)

    # Dropdown to select Algorithm for Crop
    crop_algo = st.selectbox("Choose Algorithm for Crop Prediction", ["Random Forest", "KNN", "XGBoost"])

    if st.button("Predict Crop"):
        features = np.array([[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]])

        if crop_algo == "Random Forest":
            prediction = crop_model_rf.predict(features)[0]
        elif crop_algo == "KNN":
            prediction = crop_model_knn.predict(features)[0]
        elif crop_algo == "XGBoost":
            prediction = crop_model_xgb.predict(features)[0]

        # 🔥 Decode prediction if it is a number
        if isinstance(prediction, (np.integer, int)):
            prediction = crop_encoder.inverse_transform([prediction])[0]

        st.success(f"🌾 Recommended Crop: **{prediction}**")

# 🧪 Fertilizer Recommendation
elif option == "Fertilizer Recommendation":
    st.header("🧪 Fertilizer Recommendation System")
    st.write("Enter soil type, crop type, and nutrient levels:")

    # Dropdowns for Soil and Crop Type
    soil_type = st.selectbox("Soil Type", soil_encoder.classes_)
    crop_type = st.selectbox("Crop Type", crop_encoder.classes_)

    # Input fields for Fertilizer Prediction
    temperature = st.number_input("Temperature (°C)", min_value=0.0, max_value=50.0, step=0.1)
    humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, step=0.1)
    moisture = st.number_input("Moisture (%)", min_value=0.0, max_value=100.0, step=0.1)
    nitrogen = st.number_input("Nitrogen (N)", min_value=0, max_value=300, step=1)
    phosphorus = st.number_input("Phosphorus (P)", min_value=0, max_value=300, step=1)
    potassium = st.number_input("Potassium (K)", min_value=0, max_value=300, step=1)

    # Dropdown to select Algorithm for Fertilizer
    fertilizer_algo = st.selectbox("Choose Algorithm for Fertilizer Prediction", ["Random Forest", "KNN", "XGBoost"])

    if st.button("Predict Fertilizer"):
        soil_encoded = soil_encoder.transform([soil_type])[0]
        crop_encoded = crop_encoder.transform([crop_type])[0]

        features = np.array([[temperature, humidity, moisture, soil_encoded, crop_encoded, nitrogen, potassium, phosphorus]])

        if fertilizer_algo == "Random Forest":
            prediction = fertilizer_model_rf.predict(features)[0]
        elif fertilizer_algo == "KNN":
            prediction = fertilizer_model_knn.predict(features)[0]
        elif fertilizer_algo == "XGBoost":
            prediction = fertilizer_model_xgb.predict(features)[0]

        # 🔥 Decode prediction if it is a number
        if isinstance(prediction, (np.integer, int)):
            prediction = fertilizer_encoder.inverse_transform([prediction])[0]

        st.success(f"🧪 Recommended Fertilizer: **{prediction}**")
        
# ✅ Footer
st.write("---")
st.write("Guided Under Prof. Vijay Rathod")
st.write("🚀 Developed by AIML-B Group 8 | Smart Agriculture Assistant") 