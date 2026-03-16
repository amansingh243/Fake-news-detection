import requests

url = "http://127.0.0.1:5000/predict"

data = {
    "text": "Stock market hits record high today."
}

response = requests.post(url, json=data)

print(response.json())