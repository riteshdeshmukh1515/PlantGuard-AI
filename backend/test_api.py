"""
PlantGuard AI - API Test Script
Quick test to verify the API is working correctly.

Usage:
    python test_api.py
"""

import requests
import json
import sys

BASE_URL = "http://localhost:8000"


def test_endpoint(method, endpoint, description, **kwargs):
    """Test an API endpoint"""
    print(f"\n🧪 Testing: {description}")
    print(f"   {method.upper()} {endpoint}")
    
    try:
        url = f"{BASE_URL}{endpoint}"
        
        if method.lower() == "get":
            response = requests.get(url, **kwargs)
        elif method.lower() == "post":
            response = requests.post(url, **kwargs)
        elif method.lower() == "delete":
            response = requests.delete(url, **kwargs)
        else:
            print(f"   ❌ Unsupported method: {method}")
            return None
        
        print(f"   Status: {response.status_code}")
        
        if response.status_code < 400:
            print(f"   ✅ Success!")
            return response.json() if response.content else {}
        else:
            print(f"   ❌ Error: {response.text}")
            return None
            
    except requests.exceptions.ConnectionError:
        print(f"   ❌ Connection failed! Is the server running?")
        return None
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
        return None


def main():
    print("=" * 50)
    print("🌱 PlantGuard AI - API Test")
    print("=" * 50)
    
    # Test root endpoint
    test_endpoint("GET", "/", "Root endpoint")
    
    # Test health check
    test_endpoint("GET", "/api/health", "Health check")
    
    # Test model info
    test_endpoint("GET", "/api/model/info", "Model info")
    
    # Test registration
    register_data = {
        "name": "Test User",
        "email": "test@example.com",
        "password": "test123"
    }
    result = test_endpoint(
        "POST", 
        "/api/auth/register", 
        "User registration",
        json=register_data
    )
    
    token = None
    if result and "access_token" in result:
        token = result["access_token"]
        print(f"   Token: {token[:20]}...")
    
    # Test login
    login_data = {
        "username": "test@example.com",
        "password": "test123"
    }
    result = test_endpoint(
        "POST", 
        "/api/auth/login", 
        "User login",
        data=login_data
    )
    
    if result and "access_token" in result:
        token = result["access_token"]
    
    # Test authenticated endpoints
    if token:
        headers = {"Authorization": f"Bearer {token}"}
        
        # Test get current user
        test_endpoint("GET", "/api/auth/me", "Get current user", headers=headers)
        
        # Test get history
        test_endpoint("GET", "/api/history", "Get scan history", headers=headers)
        
        # Test get stats
        test_endpoint("GET", "/api/stats", "Get statistics", headers=headers)
        
        # Test prediction with a dummy image
        print(f"\n🧪 Testing: Disease prediction")
        print(f"   POST /api/predict")
        try:
            # Create a small dummy image
            from PIL import Image
            import io
            
            img = Image.new('RGB', (224, 224), color='green')
            img_bytes = io.BytesIO()
            img.save(img_bytes, format='JPEG')
            img_bytes.seek(0)
            
            response = requests.post(
                f"{BASE_URL}/api/predict",
                headers=headers,
                files={"file": ("test_leaf.jpg", img_bytes, "image/jpeg")}
            )
            
            print(f"   Status: {response.status_code}")
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Success!")
                print(f"   Disease: {result.get('disease')}")
                print(f"   Confidence: {result.get('confidence')}%")
                print(f"   Plant: {result.get('plant')}")
            else:
                print(f"   ❌ Error: {response.text}")
        except ImportError:
            print(f"   ⚠️  Pillow not installed, skipping image test")
        except Exception as e:
            print(f"   ❌ Error: {str(e)}")
    
    print("\n" + "=" * 50)
    print("🎉 API Test Complete!")
    print("=" * 50)
    print(f"\n📚 Full API docs: {BASE_URL}/docs")


if __name__ == "__main__":
    main()
