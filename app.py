from flask import Flask, jsonify, request
from flask_cors import CORS
from db import engine, alerts_table, Session
from ai_model import DisasterModel
from config import MODEL_PATH
import datetime
import sqlalchemy

app = Flask(__name__)
CORS(app)

model = None
try:
    model = DisasterModel()
except Exception as e:
    print("Model load failed:", e)

@app.route("/health")
def health():
    return jsonify({"status": "ok", "time": datetime.datetime.utcnow().isoformat()})

@app.route("/ingest", methods=["POST"])
def ingest():
    data = request.json
    if not data:
        return jsonify({"error": "no data"}), 400
    severity = "unknown"
    try:
        if model:
            severity = model.predict_severity(float(data.get("magnitude", 0.0)), data.get("text", ""))
    except Exception as e:
        severity = "unknown"
    ins = alerts_table.insert().values(
        alert_id=data.get("alert_id"),
        type=data.get("type"),
        magnitude=float(data.get("magnitude", 0.0)),
        text=data.get("text"),
        severity=severity,
        timestamp=data.get("timestamp"),
        lat=float(data.get("lat")) if data.get("lat") else None,
        lon=float(data.get("lon")) if data.get("lon") else None,
        city=data.get("city")
    )
    conn = engine.connect()
    conn.execute(ins)
    conn.close()
    return jsonify({"status": "stored", "severity": severity})

@app.route("/alerts", methods=["GET"])
def get_alerts():
    conn = engine.connect()
    sel = alerts_table.select().order_by(sqlalchemy.desc(alerts_table.c.id)).limit(200)
    result = conn.execute(sel).fetchall()
    conn.close()
    rows = []
    for r in result:
        rows.append({k: v for k, v in r.items()})
    return jsonify(rows)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
