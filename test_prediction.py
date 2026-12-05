
import requests

url = "http://127.0.0.1:5000/predict"

# Synthetic demonstration input only
valid_data = {
    "Pregnancies": 2,
    "Glucose": 120,
    "BloodPressure": 70,
    "SkinThickness": 20,
    "Insulin": 80,
    "BMI": 25.0,
    "DiabetesPedigreeFunction": 0.5,
    "Age": 30
}


def test_api(test_name, data, expected_status):

    print("\n==========", test_name, "==========")

    try:
        response = requests.post(
            url,
            json=data,
            timeout=10
        )

        print("Status Code:", response.status_code)
        print("Response:", response.json())

        if response.status_code == expected_status:
            print("TEST PASSED")
        else:
            print("TEST FAILED")

    except requests.RequestException as error:
        print("Connection Error:", error)


# Test 1: Valid input
test_api(
    "VALID INPUT TEST",
    valid_data,
    200
)

# Test 2: Missing field
missing_data = valid_data.copy()
missing_data.pop("Glucose")

test_api(
    "MISSING FIELD TEST",
    missing_data,
    400
)

# Test 3: Negative value
negative_data = valid_data.copy()
negative_data["Glucose"] = -10

test_api(
    "NEGATIVE VALUE TEST",
    negative_data,
    400
)

# Test 4: Invalid text
invalid_data = valid_data.copy()
invalid_data["BMI"] = "hello"

test_api(
    "INVALID TEXT TEST",
    invalid_data,
    400
)
