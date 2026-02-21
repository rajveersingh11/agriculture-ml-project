"""
Test script for the Agriculture ML API

Make sure the backend is running before executing this script:
    python app.py
"""

import requests
import json

BASE_URL = "http://localhost:5000/api"

def test_health():
    """Test health check endpoint"""
    print("\n" + "="*50)
    print("Testing Health Check Endpoint")
    print("="*50)
    
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def test_crop_recommendation():
    """Test crop recommendation endpoint"""
    print("\n" + "="*50)
    print("Testing Crop Recommendation Endpoint")
    print("="*50)
    
    payload = {
        "N": 90,
        "P": 42,
        "K": 43,
        "temperature": 28,
        "humidity": 70,
        "ph": 6.5,
        "rainfall": 200
    }
    
    print(f"Request: {json.dumps(payload, indent=2)}")
    response = requests.post(f"{BASE_URL}/crops/recommend", json=payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def test_fertilizer_calculation():
    """Test fertilizer calculation endpoint"""
    print("\n" + "="*50)
    print("Testing Fertilizer Calculation Endpoint")
    print("="*50)
    
    payload = {
        "crop": "rice",
        "current_npk": {
            "N": 40,
            "P": 30,
            "K": 35
        },
        "soil_ph": 6.5,
        "area_hectares": 2.5
    }
    
    print(f"Request: {json.dumps(payload, indent=2)}")
    response = requests.post(f"{BASE_URL}/fertilizer/calculate", json=payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def test_full_analysis():
    """Test complete farm analysis endpoint"""
    print("\n" + "="*50)
    print("Testing Full Farm Analysis Endpoint")
    print("="*50)
    
    payload = {
        "location": {"lat": 28.6139, "lng": 77.2090},
        "soil_data": {
            "N": 40,
            "P": 30,
            "K": 35,
            "ph": 6.5,
            "organic_matter": 2.5,
            "moisture": 45
        },
        "area_hectares": 2.5
    }
    
    print(f"Request: {json.dumps(payload, indent=2)}")
    response = requests.post(f"{BASE_URL}/analyze", json=payload)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"\n✅ Analysis Complete!")
        print(f"\nSoil Health: {result['analysis']['soil_health']['rating']}")
        print(f"Score: {result['analysis']['soil_health']['score']}/100")
        print(f"\nTop 3 Recommended Crops:")
        for i, crop in enumerate(result['analysis']['crop_recommendations'], 1):
            print(f"  {i}. {crop['crop']} - {crop['suitability']} ({crop['confidence']*100:.1f}%)")
    else:
        print(f"Error: {response.text}")

def test_weather():
    """Test weather endpoint"""
    print("\n" + "="*50)
    print("Testing Weather Endpoint")
    print("="*50)
    
    response = requests.get(f"{BASE_URL}/weather/current?lat=28.6139&lon=77.2090")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def main():
    """Run all tests"""
    print("🧪 Starting API Tests...")
    print("Make sure the backend is running on http://localhost:5000")
    
    try:
        test_health()
        test_crop_recommendation()
        test_fertilizer_calculation()
        test_weather()
        test_full_analysis()
        
        print("\n" + "="*50)
        print("✅ All tests completed!")
        print("="*50)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to backend")
        print("Make sure the backend is running: python app.py")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()
