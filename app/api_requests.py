import requests
import random

url = "http://localhost:8001/predict"

for _ in range(50):
    # Fake data: Tiny houses (Area = 500)
    # Your training data average was likely 5000+
    data = {
        "area": random.randint(400, 600), 
        "bedrooms": 1,
        "bathrooms": 1,
        "stories": 1,
        "parking": 0,
        "mainroad": "yes",
        "guestroom": "no",
        "basement": "no",
        "hotwaterheating": "no",
        "airconditioning": "no",
        "prefarea": "no",
        "furnishingstatus": "unfurnished"
    }
    requests.post(url, json=data)

print("Spam complete.")