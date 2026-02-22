from flask import Flask, render_template, request, jsonify
import datetime
import sqlite3

app = Flask(__name__)

EMERGENCY_KEYWORDS = ["help", "stop", "danger", "leave me", "emergency", "save me"]

# ---------- DATABASE SETUP ----------
def init_db():
    conn = sqlite3.connect("safesphere.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT,
            alert_status TEXT,
            latitude TEXT,
            longitude TEXT,
            timestamp TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

def detect_emergency(text):
    text = text.lower()
    for word in EMERGENCY_KEYWORDS:
        if word in text:
            return True
    return False

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    text = data.get("text", "")
    latitude = data.get("latitude")
    longitude = data.get("longitude")
    timestamp = str(datetime.datetime.now())

    alert = detect_emergency(text)

    alert_status = "ALERT" if alert else "SAFE"

    # Save to database
    conn = sqlite3.connect("safesphere.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO incidents (text, alert_status, latitude, longitude, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (text, alert_status, latitude, longitude, timestamp))
    conn.commit()
    conn.close()

    if alert:
        return jsonify({
            "status": "🚨 ALERT TRIGGERED",
            "message": "Emergency detected. Location logged and shared.",
            "location": f"Lat: {latitude}, Lon: {longitude}",
            "time": timestamp
        })
    else:
        return jsonify({
            "status": "✅ SAFE",
            "message": "No emergency detected.",
            "time": timestamp
        })

@app.route("/history")
def history():
    conn = sqlite3.connect("safesphere.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM incidents ORDER BY id DESC")
    records = cursor.fetchall()
    conn.close()

    return render_template("history.html", records=records)

if __name__ == "__main__":
    app.run(debug=True)