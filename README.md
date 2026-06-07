# 🌱 PlantGuard AI - Plant Disease Detection

An AI-powered web application for detecting plant diseases from leaf images using deep learning.

![PlantGuard AI](https://img.shields.io/badge/PlantGuard-AI-green)
![React](https://img.shields.io/badge/React-19-blue)
![Tailwind](https://img.shields.io/badge/Tailwind-4-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15-orange)

## 🎯 Features

| Feature | Description |
|---------|-------------|
| 🔬 **Disease Detection** | Upload/capture leaf images for instant AI analysis |
| 🌿 **38+ Diseases** | Covers 14 plant species including Tomato, Potato, Corn, Apple, Grape |
| 📊 **Dashboard** | Interactive charts and analytics with Recharts |
| 📱 **Responsive** | Works on desktop, tablet, and mobile |
| 🌙 **Dark Mode** | Toggle between light and dark themes |
| 🌐 **Multilingual** | English, Hindi (हिंदी), Marathi (मराठी) |
| 🔐 **Authentication** | User registration and login |
| 📋 **Scan History** | Track all previous detections |
| 💊 **Treatment Info** | Symptoms, causes, prevention, and treatment |

## 🚀 Quick Start

### Frontend (Already Running)

The React frontend is ready! Register an account and start scanning.

### Backend (For Real Model)

```bash
# Install dependencies
cd backend
pip install -r requirements.txt

# Run API server (demo mode)
python main.py

# Train your model (with PlantVillage dataset)
python train_model.py --dataset_path /path/to/PlantVillage --epochs 25
```

## 📁 Project Structure

```
├── src/
│   ├── components/     # Navbar, shared components
│   ├── contexts/       # Auth, Theme, Scan state
│   ├── data/           # Disease information (38+ entries)
│   ├── i18n/           # Translations (EN/HI/MR)
│   ├── pages/          # Home, Login, Dashboard, Scan, History, Settings
│   ├── services/       # API communication
│   ├── types/          # TypeScript interfaces
│   └── utils/          # Helpers, seed data
├── backend/
│   ├── main.py         # FastAPI server
│   ├── train_model.py  # Model training script
│   └── requirements.txt
└── index.html
```

## 🧠 Model Training

### Dataset

Download the [PlantVillage Dataset](https://www.kaggle.com/datasets/emmarex/plantdisease) from Kaggle.

### Training Command

```bash
python backend/train_model.py \
  --dataset_path ./PlantVillage \
  --output_dir ./backend/model \
  --epochs 25 \
  --batch_size 32 \
  --image_size 224 \
  --learning_rate 0.001
```

### Model Architecture

```
Conv2D(32) → BN → Conv2D(32) → BN → MaxPool → Dropout(0.25)
Conv2D(64) → BN → Conv2D(64) → BN → MaxPool → Dropout(0.25)
Conv2D(128) → BN → Conv2D(128) → BN → MaxPool → Dropout(0.25)
Conv2D(256) → BN → Conv2D(256) → BN → MaxPool → Dropout(0.25)
GlobalAvgPool → Dense(512) → BN → Dropout(0.5) → Dense(256) → BN → Dropout(0.5) → Softmax(38)
```

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Register user |
| POST | `/api/auth/login` | Login user |
| GET | `/api/auth/me` | Current user |
| POST | `/api/predict` | Disease prediction |
| GET | `/api/history` | Scan history |
| DELETE | `/api/history/{id}` | Delete scan |
| GET | `/api/stats` | Dashboard stats |
| GET | `/api/model/info` | Model info |

## 🛠️ Technologies

**Frontend:**
- React 19 + TypeScript
- Tailwind CSS 4
- React Router DOM
- Recharts
- i18next
- Axios

**Backend:**
- FastAPI
- TensorFlow/Keras
- Pillow
- NumPy
- JWT Authentication

## 📄 License

MIT License
