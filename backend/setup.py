"""
PlantGuard AI - Setup Script
Run this script to install dependencies and set up the backend.

Compatible with Python 3.13.x

Usage:
    python setup.py
"""

import subprocess
import sys
import os


def run_command(cmd, description):
    """Run a command and print status"""
    print(f"\n📦 {description}...")
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} - Success!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - Failed!")
        print(f"   Error: {e.stderr}")
        return False


def check_python_version():
    """Check Python version"""
    version = sys.version_info
    print(f"🐍 Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 9):
        print("❌ Python 3.9+ is required!")
        return False
    
    if version.minor >= 13:
        print("ℹ️  Python 3.13 detected - using compatible packages")
    
    return True


def main():
    print("=" * 50)
    print("🌱 PlantGuard AI - Backend Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Upgrade pip
    run_command(f"{sys.executable} -m pip install --upgrade pip", "Upgrading pip")
    
    # Install core packages first
    print("\n📦 Installing core packages...")
    
    core_packages = [
        "fastapi>=0.109.0",
        "uvicorn[standard]>=0.27.0",
        "python-multipart>=0.0.6",
        "pydantic>=2.5.0",
        "python-dotenv>=1.0.0",
    ]
    
    for pkg in core_packages:
        run_command(f"{sys.executable} -m pip install {pkg}", f"Installing {pkg.split('>=')[0]}")
    
    # Install auth packages
    print("\n📦 Installing authentication packages...")
    auth_packages = [
        "python-jose[cryptography]>=3.3.0",
        "passlib[bcrypt]>=1.7.4",
        "bcrypt>=4.1.0",
    ]
    
    for pkg in auth_packages:
        run_command(f"{sys.executable} -m pip install {pkg}", f"Installing {pkg.split('>=')[0]}")
    
    # Install image processing
    print("\n📦 Installing image processing packages...")
    image_packages = [
        "Pillow>=10.2.0",
        "numpy>=1.26.0",
    ]
    
    for pkg in image_packages:
        run_command(f"{sys.executable} -m pip install {pkg}", f"Installing {pkg.split('>=')[0]}")
    
    # Try to install TensorFlow
    print("\n📦 Installing TensorFlow (this may take a while)...")
    tf_installed = run_command(
        f"{sys.executable} -m pip install tensorflow>=2.16.0",
        "Installing TensorFlow"
    )
    
    if not tf_installed:
        print("\n⚠️  TensorFlow installation failed.")
        print("   The API will run in demo mode with simulated predictions.")
        print("\n   To install TensorFlow manually, try:")
        print("     pip install tensorflow")
        print("   or")
        print("     pip install tf-nightly")
    
    # Create model directory
    os.makedirs("model", exist_ok=True)
    print("\n📁 Created 'model' directory")
    
    # Print summary
    print("\n" + "=" * 50)
    print("🎉 Setup Complete!")
    print("=" * 50)
    print("\n🚀 To start the API server:")
    print("   python main.py")
    print("\n📚 API documentation will be available at:")
    print("   http://localhost:8000/docs")
    print("\n🧠 To train a model:")
    print("   python train_model.py --dataset_path /path/to/PlantVillage")
    print("=" * 50)


if __name__ == "__main__":
    main()
