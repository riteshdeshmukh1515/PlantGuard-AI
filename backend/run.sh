#!/bin/bash

echo "========================================"
echo " PlantGuard AI - Backend Server"
echo "========================================"
echo ""

# Check Python version
python3 --version || python --version
echo ""

# Check if requirements are installed
echo "Checking dependencies..."
if ! python3 -c "import fastapi" 2>/dev/null && ! python -c "import fastapi" 2>/dev/null; then
    echo "Installing dependencies..."
    pip3 install -r requirements.txt || pip install -r requirements.txt
fi

# Start the server
echo ""
echo "Starting API server..."
echo "API Docs: http://localhost:8000/docs"
echo ""
python3 main.py || python main.py
