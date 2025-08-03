from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime

DB_PATH = "experiments.db"
app = Flask(__name__)

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute(
            "CREATE TABLE IF NOT EXISTS experiments (id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "name TEXT, params TEXT, metrics TEXT, created_at TEXT)"
        )
    conn.close()

@app.route("/log", methods=["POST"])
def log():
    data = request.json
    name = data.get("name")
    params = data.get("params")
    metrics = data.get("metrics")
    ts = datetime.utcnow().isoformat()
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("INSERT INTO experiments (name, params, metrics, created_at) VALUES (?,?,?,?)",
                  (name, str(params), str(metrics), ts))
        conn.commit()
    return jsonify({"status": "logged", "timestamp": ts})

@app.route("/experiments", methods=["GET"])
def list_experiments():
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        rows = c.execute("SELECT * FROM experiments ORDER BY id DESC").fetchall()
    data = [
        {
            "id": r[0],
            "name": r[1],
            "params": r[2],
            "metrics": r[3],
            "created_at": r[4]
        } for r in rows
    ]
    return jsonify(data)

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
