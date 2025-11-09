import requests
import json

url = "http://127.0.0.1:7000/token"
headers = {"Content-Type": "application/json"}
payload = {"identity": "test-user"}

try:
    response = requests.post(url, headers=headers, json=payload)
    print("\n✅ Status Code:", response.status_code)
    print("\n✅ Response Headers:", response.headers)
    print("\n✅ JSON Response:")
    print(json.dumps(response.json(), indent=4))
except requests.exceptions.RequestException as e:
    print("❌ Error:", e)
except ValueError:
    print("⚠️ Response is not JSON:\n", response.text)
