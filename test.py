import requests

url = "http://127.0.0.1:5000/optimize"

data = {
    "profit_A": 40,
    "profit_B": 30,
    "machine_hours": 100,
    "labor_hours": 120,
    "machine_A": 2,
    "machine_B": 1,
    "labor_A": 3,
    "labor_B": 2
}

response = requests.post(url, json=data)
print(response.json())
