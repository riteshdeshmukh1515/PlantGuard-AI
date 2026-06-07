# 🌱 PlantGuard AI - Intelligent Plant Disease Detection System

![PlantGuard AI](https://img.shields.io/badge/PlantGuard-AI-green)
![React](https://img.shields.io/badge/React-19-blue)
![TypeScript](https://img.shields.io/badge/TypeScript-5.x-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 📖 Overview

PlantGuard AI is a full-stack AI-powered web application designed to help farmers, agricultural professionals, researchers, and gardening enthusiasts detect plant diseases from leaf images using Deep Learning and Computer Vision.

The system allows users to upload images of plant leaves and receive instant disease predictions, confidence scores, disease descriptions, symptoms, causes, prevention techniques, and treatment recommendations.

The project combines a modern React frontend with a FastAPI backend and a Convolutional Neural Network (CNN) model trained on the PlantVillage dataset.

---

# 🎯 Project Objectives

Agricultural losses due to plant diseases can significantly impact crop yield and food production.

The objectives of PlantGuard AI are:

* Detect plant diseases automatically using AI.
* Provide accurate and fast predictions.
* Help farmers identify diseases at an early stage.
* Suggest treatment and prevention measures.
* Make disease detection accessible through a user-friendly web interface.
* Support multiple languages for wider accessibility.

---

# ✨ Key Features

## 🔬 AI-Based Disease Detection

* Upload leaf images from device
* Instant disease prediction
* Confidence score calculation
* Deep learning-powered image classification
* Support for healthy and diseased plants

---

## 🌿 Multi-Plant Disease Coverage

Supports disease detection for multiple crops including:

### Tomato

* Early Blight
* Late Blight
* Leaf Mold
* Septoria Leaf Spot
* Mosaic Virus
* Target Spot
* Spider Mites
* Bacterial Spot

### Potato

* Early Blight
* Late Blight
* Healthy

### Corn (Maize)

* Common Rust
* Gray Leaf Spot
* Northern Leaf Blight
* Healthy

### Apple

* Apple Scab
* Cedar Apple Rust
* Black Rot
* Healthy

### Grape

* Black Rot
* Esca
* Leaf Blight
* Healthy

### Additional Plants

* Peach
* Pepper
* Strawberry
* Cherry

Total Coverage:

✅ 38+ Disease Classes

---

## 📊 Interactive Dashboard

The dashboard provides:

* Total scans performed
* Disease statistics
* Detection trends
* Recent scan activity
* Visual analytics using charts

---

## 📱 Fully Responsive Design

The application is optimized for:

* Desktop Computers
* Laptops
* Tablets
* Smartphones

---

## 🌙 Dark & Light Theme

Users can switch between:

* Light Mode
* Dark Mode

for improved user experience.

---

## 🌐 Multilingual Support

Supported Languages:

* English
* Hindi (हिंदी)
* Marathi (मराठी)

Language switching is available directly from the application.

---

## 🔐 Secure Authentication

Authentication features include:

* User Registration
* Login
* Logout
* Protected Routes
* Session Management

---

## 📋 Scan History

Users can:

* View previous scans
* Search scan history
* Track disease predictions
* Analyze previous detections

---

## 💊 Disease Information Database

Every disease entry contains:

### Symptoms

Visible symptoms caused by the disease.

### Causes

Reasons behind disease occurrence.

### Prevention

Best agricultural practices to avoid infection.

### Treatment

Suggested treatment and control methods.

---

# 🏗️ System Architecture

```text
User
 │
 ▼
React Frontend
 │
 ▼
FastAPI Backend
 │
 ▼
TensorFlow Model
 │
 ▼
Disease Prediction
 │
 ▼
Results + Treatment Recommendations
```

---

# 🛠️ Technology Stack

## Frontend

| Technology       | Purpose              |
| ---------------- | -------------------- |
| React 19         | UI Development       |
| TypeScript       | Type Safety          |
| Vite             | Build Tool           |
| Tailwind CSS     | Styling              |
| React Router DOM | Routing              |
| Axios            | API Communication    |
| Recharts         | Analytics Charts     |
| i18next          | Internationalization |

---

## Backend

| Technology | Purpose               |
| ---------- | --------------------- |
| FastAPI    | REST API              |
| Python     | Backend Logic         |
| JWT        | Authentication        |
| Pillow     | Image Processing      |
| NumPy      | Numerical Computation |

---

## Machine Learning

| Technology           | Purpose              |
| -------------------- | -------------------- |
| TensorFlow           | Deep Learning        |
| Keras                | CNN Implementation   |
| CNN                  | Image Classification |
| PlantVillage Dataset | Training Data        |

---

# 📂 Project Structure

```text
## 📁 Project Structure

```text
PlantGuard-AI/
│
├── backend/
│   ├── main.py                 # FastAPI backend server
│   ├── train_model.py          # CNN model training script
│   ├── requirements.txt        # Python dependencies
│   ├── setup.py                # Backend setup script
│   ├── run.bat                 # Windows startup script
│   ├── run.sh                  # Linux/Mac startup script
│   ├── test_api.py             # API testing script
│   └── model/
│       └── best_model.keras    # Trained model file
│
├── src/
│   ├── components/
│   │   └── Navbar.tsx
│   │
│   ├── contexts/
│   │   ├── AuthContext.tsx
│   │   ├── ScanContext.tsx
│   │   └── ThemeContext.tsx
│   │
│   ├── pages/
│   │   ├── HomePage.tsx
│   │   ├── LoginPage.tsx
│   │   ├── RegisterPage.tsx
│   │   ├── DashboardPage.tsx
│   │   ├── ScanPage.tsx
│   │   ├── HistoryPage.tsx
│   │   └── SettingsPage.tsx
│   │
│   ├── services/
│   │   └── api.ts
│   │
│   ├── i18n/
│   │   └── index.ts
│   │
│   ├── types/
│   │   └── index.ts
│   │
│   ├── utils/
│   │   ├── cn.ts
│   │   └── seedData.ts
│   │
│   ├── App.tsx
│   ├── main.tsx
│   └── index.css
│
├── index.html
├── package.json
├── package-lock.json
├── tsconfig.json
├── vite.config.ts
│
├── README.md
├── SETUP.md
└── .gitignore
```

```

---

# ⚙️ Installation Guide

## 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/PlantGuard-AI.git
cd PlantGuard-AI
```

---

## 2️⃣ Frontend Setup

Install dependencies:

```bash
npm install
```

Start frontend:

```bash
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

---

## 3️⃣ Backend Setup

Move to backend directory:

```bash
cd backend
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run backend:

```bash
python main.py
```

Backend URL:

```text
http://localhost:8000
```

Swagger Documentation:

```text
http://localhost:8000/docs
```

---

# 🧠 Model Training

## Dataset

Download PlantVillage Dataset:

https://www.kaggle.com/datasets/emmarex/plantdisease

---

## Training Command

```bash
python train_model.py --dataset_path /path/to/PlantVillage --epochs 25
```

Example:

```bash
python train_model.py --dataset_path ./PlantVillage --epochs 25
```

---

# 🧬 CNN Model Architecture

```text
Input Image (224x224x3)

↓
Conv2D (32)
↓
Batch Normalization
↓
Max Pooling

↓
Conv2D (64)
↓
Batch Normalization
↓
Max Pooling

↓
Conv2D (128)
↓
Batch Normalization
↓
Max Pooling

↓
Conv2D (256)
↓
Batch Normalization
↓
Max Pooling

↓
Global Average Pooling

↓
Dense (512)

↓
Dense (256)

↓
Softmax (38 Classes)
```

---

# 📡 API Endpoints

| Method | Endpoint           | Description          |
| ------ | ------------------ | -------------------- |
| POST   | /api/auth/register | Register User        |
| POST   | /api/auth/login    | Login User           |
| GET    | /api/auth/me       | Current User         |
| POST   | /api/predict       | Disease Prediction   |
| GET    | /api/history       | Scan History         |
| DELETE | /api/history/{id}  | Delete Scan          |
| GET    | /api/stats         | Dashboard Statistics |
| GET    | /api/model/info    | Model Information    |

---

# 📷 Screenshots




<img width="1729" height="858" alt="Screenshot 2026-06-07 135854" src="https://github.com/user-attachments/assets/184e3467-e788-4f7a-9ce0-9f85b7cad0fe" />



<img width="1142" height="884" alt="Screenshot 2026-06-07 133815" src="https://github.com/user-attachments/assets/36856231-6b55-48ee-a43c-1535a17a8ab8" />



<img width="1124" height="821" alt="Screenshot 2026-06-07 135510" src="https://github.com/user-attachments/assets/9d2abe0f-b04b-46fa-9330-17e199d18d44" />






---

# 🚀 Future Enhancements

* Mobile Application
* Cloud Deployment
* Real-Time Camera Detection
* Transfer Learning Models
* AI Chatbot for Farmers
* Weather-Based Disease Prediction
* Agricultural Recommendation System

---

# 🤝 Contributing

Contributions are welcome.

1. Fork Repository
2. Create New Branch
3. Commit Changes
4. Push Branch
5. Create Pull Request

---

# 📜 License

This project is licensed under the MIT License.

---

# 👨‍💻 Developer

**Ritesh Deshmukh**

PlantGuard AI was developed as a Machine Learning and Full-Stack Web Development project to demonstrate the application of Artificial Intelligence in Agriculture.

⭐ If you found this project useful, consider giving the repository a star.
