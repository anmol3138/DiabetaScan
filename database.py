
import sqlite3
from datetime import datetime

DATABASE_NAME = "diabetascan.db"


def initialize_database():

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS prediction_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            model_result TEXT NOT NULL,
            probability REAL NOT NULL
        )
    """)

    connection.commit()
    connection.close()

    print("Database initialized successfully!")


def save_prediction(model_result, probability):

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO prediction_history
        (created_at, model_result, probability)
        VALUES (?, ?, ?)
    """, (created_at, model_result, probability))

    connection.commit()
    connection.close()


def get_predictions():

    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM prediction_history
        ORDER BY id DESC
    """)

    predictions = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return predictions


if __name__ == "__main__":
    initialize_database()
