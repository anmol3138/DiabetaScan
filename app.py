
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
        database=os.getenv("DB_NAME", "diabetascan_db"),
        connection_timeout=5
    )


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Health Check API
@app.route("/health")
def health():
    return jsonify({
        "status": "success",
        "model_loaded": True
    })


# Model Information API
@app.route("/model-info")
def model_info():
    return jsonify({
        "model_type": type(model).__name__,
        "threshold": threshold,
        "number_of_features": len(features),
        "features": features
    })


# Prediction API
@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Please provide valid JSON input"
        }), 400

    # Validate input data
    try:
        values = []

        for feature in features:

            if feature not in data:
                raise ValueError()

            value = float(data[feature])

            if not math.isfinite(value) or value < 0:
                raise ValueError()

            values.append(value)

    except (KeyError, TypeError, ValueError):
        return jsonify({
            "status": "error",
            "error": "All 8 features must contain valid non-negative numbers."
        }), 400

    # Prepare input for ML model
    input_df = pd.DataFrame(
        [values],
        columns=features
    )

    # Generate prediction
    probability = float(
        model.predict_proba(input_df)[0][1]
    )

    prediction = int(probability >= threshold)

    model_result = (
        "Higher model-estimated risk category"
        if prediction == 1
        else "Lower model-estimated risk category"
    )

    estimated_probability = round(
        probability * 100, 2
    )

    # Save prediction in MySQL
    connection = None
    cursor = None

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

    except mysql.connector.Error:
        app.logger.exception(
            "MySQL prediction history save failed"
        )

        return jsonify({
            "error": "Prediction generated, but database saving failed."
        }), 500

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None and connection.is_connected():
            connection.close()

    # Return prediction response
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


# Prediction History API
@app.route("/history", methods=["GET"])
def history():

    connection = None
    cursor = None

    try:
        connection = get_db_connection()

        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT id, created_at, model_result, probability
            FROM prediction_history
            ORDER BY id DESC
        """

        cursor.execute(query)

        records = cursor.fetchall()

        # Convert database values into JSON-compatible values
        for record in records:

            if record["created_at"] is not None:
                record["created_at"] = (
                    record["created_at"].strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
                )

            if record["probability"] is not None:
                record["probability"] = float(
                    record["probability"]
                )

        return jsonify({
            "status": "success",
            "history": records
        })

    except mysql.connector.Error:
        app.logger.exception(
            "Unable to fetch prediction history"
        )

        return jsonify({
            "error": "Unable to fetch prediction history"
        }), 500

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None and connection.is_connected():
            connection.close()


# Run Flask Application
if __name__ == "__main__":
    app.run(debug=True)
