
import requests

url = "http://127.0.0.1:5000/predict"

# Synthetic demonstration input only
data = {
    "Pregnancies": 2,
    "Glucose": 120,
    "BloodPressure": 70,
    "SkinThickness": 20,
    "Insulin": 80,
    "BMI": 25.0,
    "DiabetesPedigreeFunction": 0.5,
    "Age": 30
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("API Response:")
print(response.json())

