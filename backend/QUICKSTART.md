# 🚀 Quick Start Guide for Python 3.13

## Step 1: Open Terminal in Backend Folder

```bash
cd backend
```

## Step 2: Install Dependencies

```bash
pip install fastapi uvicorn python-multipart python-jose passlib bcrypt Pillow numpy pydantic
```

## Step 3: (Optional) Install TensorFlow for Real Predictions

```bash
pip install tensorflow
```

> ⚠️ If TensorFlow fails to install, the app will still work with **demo predictions**.

## Step 4: Start the Server

```bash
python main.py
```

You should see:
```
==================================================
🌱 PlantGuard AI API Starting...
==================================================
⚠️ Model file not found at: model/plant_disease_model.keras
📝 Using demo mode with simulated predictions
📊 Disease classes: 38
🔗 API Docs: http://localhost:8000/docs
==================================================
```

## Step 5: Test the API

Open http://localhost:8000/docs in your browser to see the Swagger UI.

## Step 6: (Optional) Train Your Model

1. Download PlantVillage dataset from Kaggle
2. Extract to a folder
3. Run:

```bash
pip install scikit-learn
python train_model.py --dataset_path /path/to/PlantVillage --epochs 25
```

4. After training, restart server with:

```bash
set MODEL_PATH=model\plant_disease_model.keras
python main.py
```

## Troubleshooting

### "No module named 'tensorflow'"
- This is OK! The app works in demo mode without TensorFlow
- To install: `pip install tensorflow`

### "Port 8000 already in use"
- Change port in main.py line: `uvicorn.run(app, host="0.0.0.0", port=8001)`

### "pip install" fails
- Try: `pip install --user <package>`
- Or use virtual environment:
  ```bash
  python -m venv venv
  venv\Scripts\activate  # Windows
  source venv/bin/activate  # Linux/Mac
  pip install -r requirements.txt
  ```
