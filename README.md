# 🌱 Smart Agriculture Assistant

An AI-powered web application for crop and fertilizer recommendations using machine learning algorithms.

## 🚀 Features

- **Crop Recommendation**: Get personalized crop suggestions based on soil nutrients and climate conditions
- **Fertilizer Recommendation**: Discover optimal fertilizer for specific crop types and soil conditions
- **Multiple ML Algorithms**: Choose from Random Forest, KNN, and XGBoost algorithms
- **Modern UI**: Built with React, Next.js, TypeScript, and Tailwind CSS
- **Fast API Backend**: RESTful API built with FastAPI for serving ML models

## 🛠️ Technology Stack

### Frontend
- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe JavaScript
- **Tailwind CSS** - Utility-first CSS framework
- **Lucide React** - Beautiful icons
- **Shadcn/ui** - Modern UI components

### Backend
- **FastAPI** - Modern, fast web framework for building APIs
- **scikit-learn** - Machine learning library
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing

## 📦 Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 18+
- npm or yarn

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Crop-Recommendation
```

### 2. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start the FastAPI server
python main.py
```

The backend will be available at `http://localhost:8000`

### 3. Frontend Setup
```bash
# Navigate to frontend directory (in a new terminal)
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

The frontend will be available at `http://localhost:3000`

## 🎯 Usage

1. **Start the Backend**: Make sure the FastAPI server is running on port 8000
2. **Start the Frontend**: Launch the Next.js development server on port 3000
3. **Access the Application**: Open your browser and go to `http://localhost:3000`

### Crop Recommendation
1. Click on "🌾 Crop Recommendation"
2. Enter soil nutrient levels (N, P, K)
3. Input environmental conditions (temperature, humidity, pH, rainfall)
4. Select your preferred ML algorithm
5. Click "Get Crop Recommendation"

### Fertilizer Recommendation
1. Click on "🧪 Fertilizer Recommendation"
2. Select soil type and crop type from dropdowns
3. Enter environmental conditions and current nutrient levels
4. Select your preferred ML algorithm
5. Click "Get Fertilizer Recommendation"

## 📊 API Endpoints

### Backend API (FastAPI)
- `GET /` - Health check
- `GET /options` - Get available soil types, crop types, and algorithms
- `POST /predict/crop` - Get crop recommendation
- `POST /predict/fertilizer` - Get fertilizer recommendation

### Example API Usage

#### Crop Prediction
```bash
curl -X POST "http://localhost:8000/predict/crop" \
     -H "Content-Type: application/json" \
     -d '{
       "nitrogen": 90,
       "phosphorus": 42,
       "potassium": 43,
       "temperature": 20.8,
       "humidity": 82.0,
       "ph": 6.5,
       "rainfall": 202.9,
       "algorithm": "Random Forest"
     }'
```

#### Fertilizer Prediction
```bash
curl -X POST "http://localhost:8000/predict/fertilizer" \
     -H "Content-Type: application/json" \
     -d '{
       "soil_type": "Loamy",
       "crop_type": "Wheat",
       "temperature": 26.0,
       "humidity": 52.0,
       "moisture": 38.0,
       "nitrogen": 37,
       "phosphorus": 0,
       "potassium": 0,
       "algorithm": "Random Forest"
     }'
```

## 🏗️ Project Structure

```
Crop-Recommendation/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── requirements.txt     # Python dependencies
│   └── venv/               # Virtual environment
├── frontend/
│   ├── app/
│   │   ├── globals.css     # Global styles
│   │   ├── layout.tsx      # Root layout
│   │   └── page.tsx        # Home page
│   ├── components/
│   │   ├── ui/             # UI components
│   │   ├── CropRecommendation.tsx
│   │   └── FertilizerRecommendation.tsx
│   ├── lib/
│   │   └── utils.ts        # Utility functions
│   ├── package.json        # Node.js dependencies
│   ├── tailwind.config.ts  # Tailwind configuration
│   └── tsconfig.json       # TypeScript configuration
├── data/                   # Dataset files
├── model/                  # Trained ML models
├── app.py                  # Original Streamlit app
└── README.md              # This file
```

## 🔧 Development

### Adding New Features
1. Backend: Add new endpoints in `backend/main.py`
2. Frontend: Create new components in `frontend/components/`
3. UI: Use existing components from `frontend/components/ui/`

### Building for Production
```bash
# Frontend
cd frontend
npm run build
npm start

# Backend
cd backend
pip install gunicorn
gunicorn main:app --host 0.0.0.0 --port 8000
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is developed by AIML-B Group 8 under the guidance of Prof. Vijay Rathod.

## 🐛 Troubleshooting

### Common Issues

1. **Backend not starting**: Ensure all Python dependencies are installed and models are in the correct directory
2. **Frontend build errors**: Make sure Node.js version is 18+ and all npm packages are installed
3. **API connection issues**: Verify both servers are running and CORS is properly configured
4. **Model loading errors**: Check that all `.pkl` files are present in the `model/` directory

### Getting Help

If you encounter issues:
1. Check the console logs for error messages
2. Verify all dependencies are installed correctly
3. Ensure the correct Python and Node.js versions are being used
4. Check that all required files (models, datasets) are present

## 🎉 Acknowledgments

- **Prof. Vijay Rathod** - Project Supervisor
- **AIML-B Group 8** - Development Team
- **scikit-learn** - Machine learning algorithms
- **Next.js Team** - React framework
- **Tailwind CSS** - Styling framework
