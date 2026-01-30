#!/usr/bin/env python3
import sys
import json
import requests

# Test function to verify search API
def test_search_api():
    """Test the search API functionality"""

    try:
        # Test URL
        url = "http://localhost:5000/search"

        # Test 1: Basic search
        print("Test 1: Basic search with no filters")
        response = requests.post(url, json={})
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        assert response.status_code == 200
        print("✓ Basic search successful")

        # Test 2: Search with text
        print("\nTest 2: Search with text filter")
        response = requests.post(url, json={"search_text": "report"})
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        assert response.status_code == 200
        print("✓ Text search successful")

        # Test 3: Search with pagination
        print("\nTest 3: Search with pagination")
        response = requests.post(url, json={"page": 1, "page_size": 5})
        print(f"Status: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        assert response.status_code == 200
        assert data.get('pagination', {}).get('page_size') == 5
        print("✓ Pagination search successful")

        # Test 4: Search with multiple filters
        print("\nTest 4: Search with multiple filters")
        response = requests.post(url, json={
            "search_text": "report",
            "tags": ["finance"],
            "departments": ["Sales"],
            "page": 1,
            "page_size": 10
        })
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        assert response.status_code == 200
        print("✓ Multiple filters search successful")

        print("\n✅ All tests passed successfully!")

    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        print(traceback.format_exc())
        return False

    return True

def main():
    """Main function to run tests"""

    print("=" * 50)
    print("Search API Test Suite")
    print("=" * 50)

    # Check if server is running
    try:
        response = requests.get("http://localhost:5000/search", timeout=2)
    except Exception as e:
        print(f"Server not running: {e}")
        print("\nPlease start the server first:")
        print("    python app.py")
        return False

    return test_search_api()

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
