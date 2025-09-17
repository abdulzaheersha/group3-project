from flask import Flask, jsonify
import mysql.connector
import os
import time

app = Flask(__name__)

# Read DB config from environment variables
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "root")
DB_NAME = os.getenv("DB_NAME", "testdb")

# Retry logic (important because MySQL may take a few seconds to start)
def get_db_connection():
    for i in range(10):  # try up to 10 times
        try:
            conn = mysql.connector.connect(
                host=DB_HOST,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME
            )
            return conn
        except mysql.connector.Error as e:
            print(f"Database not ready, retrying ({i+1}/10)... {e}")
            time.sleep(3)
    raise Exception("Could not connect to database after 10 tries.")

@app.route("/api/hello", methods=["GET"])
def hello():
    return jsonify({"message": "Hello from Flask Backend!"})

@app.route("/api/users", methods=["GET"])
def get_users():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM users")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify([{"id": r[0], "name": r[1]} for r in rows])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
