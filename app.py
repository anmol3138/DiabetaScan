
from flask import Flask, jsonify, request, render_template
import joblib
import pandas as pd
import math
import os
import mysql.connector
from dotenv import load_dotenv

app = Flask(__name__)

# Load environment variables
load_dotenv()

# Load final ML model
model_package = joblib.load("models/diabetascan_final.pkl")

model = model_package["model"]
threshold = model_package["threshold"]
features = model_package["features"]


# MySQL Database Connection
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "diabetascan_db")
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "success",
        "model_loaded": True
    })


@app.route("/model-info")
def model_info():
    return jsonify({
        "model_type": type(model).__name__,
        "threshold": threshold,
        "number_of_features": len(features),
        "features": features
    })


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Please provide valid JSON input"
        }), 400

    try:
        values = []

        for feature in features:
            value = float(data[feature])

            if not math.isfinite(value) or value < 0:
                raise ValueError()

            values.append(value)

    except (KeyError, TypeError, ValueError):
        return jsonify({
            "error": "All 8 features must contain valid non-negative numbers"
        }), 400

    input_df = pd.DataFrame([values], columns=features)

    probability = float(model.predict_proba(input_df)[0][1])

    prediction = int(probability >= threshold)

    model_result = (
        "Higher model-estimated risk category"
        if prediction == 1
        else "Lower model-estimated risk category"
    )

    estimated_probability = round(probability * 100, 2)

    # Save prediction result in MySQL
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO prediction_history
            (model_result, probability)
            VALUES (%s, %s)
        """

        cursor.execute(
            query,
            (model_result, estimated_probability)
        )

        connection.commit()

        cursor.close()
        connection.close()

    except mysql.connector.Error:
        app.logger.exception("MySQL prediction history save failed")
        return jsonify({
            "error": "Prediction generated, but database saving failed."
        }), 500

    return jsonify({
        "status": "success",
        "prediction": prediction,
        "estimated_probability": estimated_probability,
        "threshold": threshold,
        "message": model_result,
        "disclaimer": (
            "Educational prototype only. "
            "This result is not a medical diagnosis."
        )
    })


if __name__ == "__main__":
    app.run(debug=True)
