# 🌱 PlantGuard AI - Backend

FastAPI backend with TensorFlow/Keras model for plant disease detection.

**✅ Compatible with Python 3.13.x**

## Quick Start

### Option 1: Easy Setup (Recommended)

```bash
cd backend

# Run the setup script
python setup.py

# Start the server
python main.py
```

### Option 2: Manual Setup

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Start the server
python main.py
```

### Option 3: Use Run Scripts

**Windows:**
```bash
run.bat
```

**Linux/Mac:**
```bash
chmod +x run.sh
./run.sh
```

## API Documentation

Once the server is running, visit:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## 🧠 Train Your Model

### Step 1: Download Dataset

Download the PlantVillage dataset from Kaggle:
https://www.kaggle.com/datasets/emmarex/plantdisease

### Step 2: Extract Dataset

Extract the dataset. The folder structure should be:
```
PlantVillage/
├── Tomato___Bacterial_spot/
│   ├── image1.jpg
│   └── ...
├── Tomato___Early_blight/
│   └── ...
├── Tomato___healthy/
│   └── ...
└── ... (38 class folders total)
```

### Step 3: Train

```bash
python train_model.py --dataset_path /path/to/PlantVillage --epochs 25
```

### Training Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `--dataset_path` | Required | Path to dataset directory |
| `--output_dir` | `model` | Directory to save trained model |
| `--epochs` | 25 | Number of training epochs |
| `--batch_size` | 32 | Batch size |
| `--image_size` | 224 | Input image dimensions |
| `--learning_rate` | 0.001 | Learning rate |
| `--validation_split` | 0.2 | Validation split ratio |

### Step 4: Run with Trained Model

```bash
# Set model path
export MODEL_PATH=model/plant_disease_model.keras  # Linux/Mac
set MODEL_PATH=model\plant_disease_model.keras      # Windows

# Start server
python main.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API info |
| GET | `/api/health` | Health check |
| POST | `/api/auth/register` | Register user |
| POST | `/api/auth/login` | Login user |
| GET | `/api/auth/me` | Get current user |
| POST | `/api/predict` | Predict disease from image |
| GET | `/api/history` | Get scan history |
| GET | `/api/history/{id}` | Get scan details |
| DELETE | `/api/history/{id}` | Delete scan |
| GET | `/api/stats` | Get dashboard statistics |
| GET | `/api/model/info` | Get model information |

## Model Architecture

```
Conv2D(32) → BN → Conv2D(32) → BN → MaxPool → Dropout
Conv2D(64) → BN → Conv2D(64) → BN → MaxPool → Dropout
Conv2D(128) → BN → Conv2D(128) → BN → MaxPool → Dropout
Conv2D(256) → BN → Conv2D(256) → BN → MaxPool → Dropout
GlobalAvgPool → Dense(512) → Dense(256) → Softmax(38)
```

## Supported Plants (14 Species, 38+ Classes)

- 🍎 Apple (4 classes)
- 🫐 Blueberry (1 class)
- 🍒 Cherry (2 classes)
- 🌽 Corn/Maize (4 classes)
- 🍇 Grape (4 classes)
- 🍊 Orange (1 class)
- 🍑 Peach (2 classes)
- 🫑 Pepper (2 classes)
- 🥔 Potato (3 classes)
- 🫐 Raspberry (1 class)
- 🫘 Soybean (1 class)
- 🎃 Squash (1 class)
- 🍓 Strawberry (2 classes)
- 🍅 Tomato (10 classes)

## Troubleshooting

### TensorFlow Installation Issues on Python 3.13

If `pip install tensorflow` fails, try:

```bash
# Option 1: Install nightly build
pip install tf-nightly

# Option 2: Use conda
conda install tensorflow

# Option 3: Use CPU-only version
pip install tensorflow-cpu
```

The API works in **demo mode** without TensorFlow installed (simulated predictions).

### Other Issues

1. **Port already in use:** Change port in `main.py` or kill process on port 8000
2. **Module not found:** Run `pip install -r requirements.txt`
3. **Permission denied:** Use `pip install --user` or virtual environment
