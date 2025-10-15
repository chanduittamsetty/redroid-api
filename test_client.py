import requests
import json

API_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    response = requests.get(f"{API_URL}/health")
    print("Health Check:")
    print(json.dumps(response.json(), indent=2))
    print()

def test_generate_session():
    """Test session generation"""
    payload = {
        "url": "https://www.google.com",
        "user_agent": "Mozilla/5.0 (Linux; Android 12; Pixel 5) AppleWebKit/537.36",
        "extra_headers": {
            "Accept-Language": "en-US,en;q=0.9"
        }
    }
    
    response = requests.post(f"{API_URL}/session/generate", json=payload)
    result = response.json()
    
    print("Session Generation:")
    print(f"Success: {result['success']}")
    print(f"\nLogs:")
    for log in result['logs']:
        print(f"  - {log}")
    
    if result['success']:
        print(f"\nStatus Code: {result['session_data']['status_code']}")
        print(f"Cookies: {len(result['cookies'])} cookies")
        print(f"Headers: {len(result['headers'])} headers")
    else:
        print(f"\nError: {result['error']}")
    print()

def test_root():
    """Test root endpoint"""
    response = requests.get(f"{API_URL}/")
    print("Root:")
    print(json.dumps(response.json(), indent=2))
    print()

if __name__ == "__main__":
    print("Testing Redroid Session API")
    print("=" * 50)
    print()
    
    try:
        test_root()
        test_health()
        test_generate_session()
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to API. Make sure the container is running.")
    except Exception as e:
        print(f"Error: {str(e)}")

