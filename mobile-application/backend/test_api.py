import requests
import json

# Base URL for the API
BASE_URL = "http://localhost:8001/api"

def test_api():
    print("🧪 Testing Farmers Market API...")
    
    # Test 1: Check if API is accessible
    try:
        response = requests.get(f"{BASE_URL}/markets/")
        print(f"✅ Markets endpoint accessible: {response.status_code}")
    except Exception as e:
        print(f"❌ Markets endpoint error: {e}")
        return
    
    # Test 2: Create a test user (using Django admin endpoint)
    user_data = {
        "username": "testfarmer",
        "email": "farmer@test.com",
        "password": "testpass123",
        "first_name": "Test",
        "last_name": "Farmer"
    }
    
    try:
        # Try to create user via admin API (this might not work, but let's try)
        response = requests.post("http://localhost:8001/admin/auth/user/add/", data=user_data)
        print(f"⚠️ Admin user creation response: {response.status_code}")
    except Exception as e:
        print(f"⚠️ Admin user creation not available: {e}")
    
    # Create user using Django management command instead
    import subprocess
    try:
        result = subprocess.run([
            "python", "manage.py", "shell", "-c",
            f"""
from django.contrib.auth.models import User
User.objects.create_user('{user_data["username"]}', '{user_data["email"]}', '{user_data["password"]}', first_name='{user_data["first_name"]}', last_name='{user_data["last_name"]}')
print("User created successfully")
"""
        ], capture_output=True, text=True, cwd=".")
        if "User created successfully" in result.stdout:
            print("✅ Test user created successfully via Django shell")
        else:
            print(f"⚠️ User creation result: {result.stdout}")
    except Exception as e:
        print(f"⚠️ User creation via shell failed: {e}")
    
    # Test 3: Login and get token
    login_data = {
        "username": "testfarmer",
        "password": "testpass123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/auth/login/", json=login_data)
        if response.status_code == 200:
            token = response.json().get("token")
            print("✅ Login successful, token received")
            headers = {"Authorization": f"Token {token}"}
        else:
            print(f"❌ Login failed: {response.status_code}")
            return
    except Exception as e:
        print(f"❌ Login error: {e}")
        return
    
    # Test 4: Create a market
    market_data = {
        "name": "Weekend Farmers Market",
        "location": "Central Park, Downtown",
        "latitude": "40.7829",
        "longitude": "-73.9654",
        "market_date": "2026-01-25",
        "start_time": "09:00:00",
        "end_time": "14:00:00"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/markets/", json=market_data, headers=headers)
        if response.status_code == 201:
            market_id = response.json().get("id")
            print(f"✅ Market created successfully with ID: {market_id}")
        else:
            print(f"❌ Market creation failed: {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"❌ Market creation error: {e}")
    
    # Test 5: List markets
    try:
        response = requests.get(f"{BASE_URL}/markets/")
        if response.status_code == 200:
            markets = response.json().get("results", response.json())
            print(f"✅ Retrieved {len(markets)} markets")
            for market in markets[:2]:  # Show first 2 markets
                print(f"   - {market.get('name')} ({market.get('status')})")
        else:
            print(f"❌ Failed to list markets: {response.status_code}")
    except Exception as e:
        print(f"❌ List markets error: {e}")
    
    print("\n🎉 API testing completed!")

if __name__ == "__main__":
    test_api()
