from flask import Flask, request, jsonify, render_template
from datetime import datetime

app = Flask(__name__)

# In-memory database simulation
latest_data = {
    "heart_rate": 0,
    "spo2": 0,
    "temperature": 0,
    "muscle_activity": 0,
    "battery": 100,
    "timestamp": ""
}

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/data', methods=['POST'])
def receive_data():
    """Simulates receiving data from the AstroHealth wearable."""
    data = request.json
    latest_data.update({
        "heart_rate": data.get("heart_rate", latest_data["heart_rate"]),
        "spo2": data.get("spo2", latest_data["spo2"]),
        "temperature": data.get("temperature", latest_data["temperature"]),
        "muscle_activity": data.get("muscle_activity", latest_data["muscle_activity"]),
        "battery": data.get("battery", latest_data["battery"]),
        "timestamp": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
    })
    return jsonify({"status": "success", "received": latest_data}), 200

@app.route('/api/latest', methods=['GET'])
def get_latest_data():
    """Frontend uses this endpoint to fetch the latest readings."""
    return jsonify(latest_data)

if __name__ == '__main__':
    app.run(debug=True)
