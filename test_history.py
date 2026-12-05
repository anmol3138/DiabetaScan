
import requests

url = "http://127.0.0.1:5000/history"

print("========== HISTORY API TEST ==========")

try:
    response = requests.get(url, timeout=10)

    print("Status Code:", response.status_code)

    result = response.json()

    print("\nAPI Status:", result.get("status"))

    history = result.get("history", [])

    print("Total Records:", len(history))

    for record in history:
        print("\nRecord ID:", record["id"])
        print("Created At:", record["created_at"])
        print("Model Result:", record["model_result"])
        print("Probability:", record["probability"])

    if response.status_code == 200:
        print("\nHISTORY API TEST PASSED")

except requests.RequestException as error:
    print("Connection Error:", error)

