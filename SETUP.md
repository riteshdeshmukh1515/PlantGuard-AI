# 🌱 PlantGuard AI - Complete Setup Guide

**Compatible with Python 3.13.x**

## Quick Start

### 1. Frontend (Already Running)

The React frontend is ready! You can:
- Register a new account
- Login and access the dashboard
- Upload leaf images for disease detection
- View scan history and analytics

### 2. Backend Setup

#### For Windows:
```bash
cd backend
run.bat
```

#### For Linux/Mac:
```bash
cd backend
chmod +x run.sh
./run.sh
```

#### Manual Setup:
```bash
cd backend

# Install core packages
pip install fastapi uvicorn python-multipart python-jose passlib bcrypt Pillow numpy pydantic

# (Optional) Install TensorFlow for real predictions
pip install tensorflow

# Start server
python main.py
```

### 3. Train Your Model (Optional)

```bash
# Install scikit-learn
pip install scikit-learn

# Download PlantVillage dataset from Kaggle
# https://www.kaggle.com/datasets/emmarex/plantdisease

# Train the model
python train_model.py --dataset_path /path/to/PlantVillage --epochs 25

# Run with trained model
set MODEL_PATH=model\plant_disease_model.keras  # Windows
export MODEL_PATH=model/plant_disease_model.keras  # Linux/Mac
python main.py
```

## Features

| Feature | Status |
|---------|--------|
| 🔬 Disease Detection | ✅ 38+ diseases |
| 📊 Dashboard Analytics | ✅ Charts & stats |
| 📱 Responsive Design | ✅ All devices |
| 🌙 Dark Mode | ✅ Toggle theme |
| 🌐 Multilingual | ✅ EN/HI/MR |
| 🔐 Authentication | ✅ Login/Register |
| 📋 Scan History | ✅ Search & filter |
| 💊 Treatment Info | ✅ Full details |

## Project Structure

```
├── src/                    # React Frontend
│   ├── components/         # Navbar
│   ├── contexts/           # State management
│   ├── data/               # Disease database
│   ├── i18n/               # Translations
│   ├── pages/              # All pages
│   ├── services/           # API calls
│   └── types/              # TypeScript types
├── backend/                # FastAPI Backend
│   ├── main.py             # API server
│   ├── train_model.py      # Model training
│   ├── setup.py            # Setup script
│   ├── test_api.py         # API tests
│   └── requirements.txt    # Dependencies
└── SETUP.md                # This file
```

## API Documentation

After starting the backend:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## Testing

```bash
cd backend
pip install requests
python test_api.py
```

## Troubleshooting

### Python 3.13 Issues

1. **TensorFlow won't install:**
   - The app works in demo mode without TensorFlow
   - Try: `pip install tensorflow-cpu` or `pip install tf-nightly`

2. **Package conflicts:**
   - Use a virtual environment:
     ```bash
     python -m venv venv
     venv\Scripts\activate  # Windows
     source venv/bin/activate  # Linux/Mac
     ```

3. **Port 8000 in use:**
   - Change port in `backend/main.py`

## Support

- API Docs: http://localhost:8000/docs
- Frontend: http://localhost:5173 (dev) or open index.html
