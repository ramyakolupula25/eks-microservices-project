from flask import Flask, jsonify, request
import os

app = Flask(__name__)

# Simulated in-memory data store
items = [
    {"id": 1, "name": "Item One"},
    {"id": 2, "name": "Item Two"},
]

@app.route("/")
def home():
    return jsonify({"service": "service-b", "status": "running", "version": "1.0"})

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

@app.route("/api/items", methods=["GET"])
def get_items():
    return jsonify({"items": items})

@app.route("/api/items", methods=["POST"])
def add_item():
    data = request.get_json()
    new_item = {"id": len(items) + 1, "name": data.get("name", "Unnamed")}
    items.append(new_item)
    return jsonify(new_item), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5001)))
