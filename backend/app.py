
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "Cybersecurity Monitoring Platform",
        "status": "online"
    })


@app.route("/api/status")
def status():
    return jsonify({
        "backend": "running",
        "scanner": "inactive",
        "monitor": "inactive"
    })


if __name__ == "__main__":
    app.run(debug=True)
