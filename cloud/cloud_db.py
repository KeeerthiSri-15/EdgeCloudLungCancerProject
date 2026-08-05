import sqlite3

DB_NAME = "cloud/cloud_predictions.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        device_id TEXT,
        filename TEXT,
        result TEXT,
        confidence REAL,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_prediction(device_id, filename, result, confidence, timestamp):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO predictions (device_id, filename, result, confidence, timestamp)
    VALUES (?, ?, ?, ?, ?)
    """, (device_id, filename, result, confidence, timestamp))

    conn.commit()
    conn.close()
