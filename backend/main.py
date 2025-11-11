from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pickle
import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from typing import List
import os

app = FastAPI(title="Smart Agriculture API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables for models and encoders
crop_models = {}
fertilizer_models = {}
soil_encoder = None
crop_encoder = None
fertilizer_encoder = None

# Pydantic models for request/response
class CropPredictionRequest(BaseModel):
    nitrogen: float
    phosphorus: float
    potassium: float
    temperature: float
    humidity: float
    ph: float
    rainfall: float
    algorithm: str = "Random Forest"

class FertilizerPredictionRequest(BaseModel):
    soil_type: str
    crop_type: str
    temperature: float
    humidity: float
    moisture: float
    nitrogen: float
    phosphorus: float
    potassium: float
    algorithm: str = "Random Forest"

class PredictionResponse(BaseModel):
    prediction: str
    algorithm_used: str

class OptionsResponse(BaseModel):
    soil_types: List[str]
    crop_types: List[str]
    algorithms: List[str]

@app.on_event("startup")
async def load_models():
    """Load all ML models and encoders on startup"""
    global crop_models, fertilizer_models, soil_encoder, crop_encoder, fertilizer_encoder
    
    try:
        # Change to parent directory to access model files
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
        # Load datasets for encoders
        crop_data = pd.read_csv(os.path.join(base_path, "data", "Crop_recommendation final.csv"))
        fertilizer_data = pd.read_csv(os.path.join(base_path, "data", "Fertilizer Prediction.csv"))
        
        # Load crop models
        crop_models = {
            "Random Forest": pickle.load(open(os.path.join(base_path, "model", "crop_recommendation.pkl"), "rb")),
            "KNN": pickle.load(open(os.path.join(base_path, "model", "crop_model_knn.pkl"), "rb")),
            "XGBoost": pickle.load(open(os.path.join(base_path, "model", "crop_model_xgb.pkl"), "rb"))
        }
        
        # Load fertilizer models
        fertilizer_models = {
            "Random Forest": pickle.load(open(os.path.join(base_path, "model", "fertilizer_model.pkl"), "rb")),
            "KNN": pickle.load(open(os.path.join(base_path, "model", "fertilizer_model_knn.pkl"), "rb")),
            "XGBoost": pickle.load(open(os.path.join(base_path, "model", "fertilizer_model_xgb.pkl"), "rb"))
        }
        
        # Initialize encoders
        soil_encoder = LabelEncoder()
        crop_encoder = LabelEncoder()
        fertilizer_encoder = LabelEncoder()
        
        # Set up encoders
        soil_encoder.classes_ = np.array(["Black", "Clayey", "Loamy", "Red", "Sandy"])
        crop_encoder.fit(crop_data['label'])
        fertilizer_encoder.fit(fertilizer_data['Fertilizer Name'])
        
        print("✅ All models and encoders loaded successfully!")
        
    except Exception as e:
        print(f"❌ Error loading models: {str(e)}")
        raise e

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Smart Agriculture API is running!", "status": "healthy"}

@app.get("/options", response_model=OptionsResponse)
async def get_options():
    """Get available options for dropdowns"""
    return OptionsResponse(
        soil_types=soil_encoder.classes_.tolist(),
        crop_types=crop_encoder.classes_.tolist(),
        algorithms=["Random Forest", "KNN", "XGBoost"]
    )

@app.post("/predict/crop", response_model=PredictionResponse)
async def predict_crop(request: CropPredictionRequest):
    """Predict the best crop based on soil and climate parameters"""
    try:
        print(f"Received crop prediction request: {request}")
        
        # Validate algorithm
        if request.algorithm not in crop_models:
            print(f"Invalid algorithm: {request.algorithm}")
            raise HTTPException(status_code=400, detail=f"Invalid algorithm selected: {request.algorithm}")
        
        # Prepare features
        features = np.array([[
            request.nitrogen, request.phosphorus, request.potassium,
            request.temperature, request.humidity, request.ph, request.rainfall
        ]])
        
        print(f"Features prepared: {features}")
        
        # Get model and make prediction
        model = crop_models[request.algorithm]
        prediction = model.predict(features)[0]
        
        print(f"Raw prediction: {prediction}")
        
        # Decode prediction if it's a number
        if isinstance(prediction, (np.integer, int)):
            prediction = crop_encoder.inverse_transform([prediction])[0]
        
        print(f"Final prediction: {prediction}")
        
        return PredictionResponse(
            prediction=str(prediction),
            algorithm_used=request.algorithm
        )
        
    except Exception as e:
        print(f"Error in crop prediction: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@app.post("/predict/fertilizer", response_model=PredictionResponse)
async def predict_fertilizer(request: FertilizerPredictionRequest):
    """Predict the best fertilizer based on soil, crop, and environmental parameters"""
    try:
        # Validate algorithm
        if request.algorithm not in fertilizer_models:
            raise HTTPException(status_code=400, detail="Invalid algorithm selected")
        
        # Validate soil and crop types
        if request.soil_type not in soil_encoder.classes_:
            raise HTTPException(status_code=400, detail="Invalid soil type")
        
        if request.crop_type not in crop_encoder.classes_:
            raise HTTPException(status_code=400, detail="Invalid crop type")
        
        # Encode categorical variables
        soil_encoded = soil_encoder.transform([request.soil_type])[0]
        crop_encoded = crop_encoder.transform([request.crop_type])[0]
        
        # Prepare features
        features = np.array([[
            request.temperature, request.humidity, request.moisture,
            soil_encoded, crop_encoded, request.nitrogen,
            request.potassium, request.phosphorus
        ]])
        
        # Get model and make prediction
        model = fertilizer_models[request.algorithm]
        prediction = model.predict(features)[0]
        
        # Decode prediction if it's a number
        if isinstance(prediction, (np.integer, int)):
            prediction = fertilizer_encoder.inverse_transform([prediction])[0]
        
        return PredictionResponse(
            prediction=str(prediction),
            algorithm_used=request.algorithm
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
