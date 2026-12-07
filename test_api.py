import urllib.request
import urllib.parse
import json

data = urllib.parse.urlencode({
    'total_sqft': '1000',
    'bhk': '2',
    'bath': '2',
    'location': 'whitefield'
}).encode('utf-8')

try:
    req = urllib.request.Request('http://127.0.0.1:5000/predict_home_price', data=data)
    req.add_header('Content-Type', 'application/x-www-form-urlencoded')
    with urllib.request.urlopen(req) as response:
        print("Success! Status:", response.status)
        result = json.loads(response.read().decode())
        print("Estimated Price:", result['estimated_price'], "Lakh")
except urllib.error.HTTPError as e:
    print(f"HTTP Error {e.code}: {e.read().decode()}")
except Exception as e:
    print(f"Error: {e}")
