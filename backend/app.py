from flask import Flask, jsonify, request
from scanner import scan_website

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
        "scanner": "active",
        "monitor": "inactive"
    })


@app.route("/api/scan", methods=["POST"])
def scan():
    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({"error": "URL is required"}), 400

    url = data["url"].strip()

    if not url.startswith(("https://", "http://")):
        return jsonify({"error": "Invalid URL format"}), 400

    results = scan_website(url)

    return jsonify({
        "url": url,
        "results": results
    })


if __name__ == "__main__":
    app.run(debug=True)

