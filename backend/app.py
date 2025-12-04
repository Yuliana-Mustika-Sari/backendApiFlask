from flask import Flask, request, jsonify
from sbox.generator import random_sbox
from sbox.chaos_generator import generate_chaos_sbox
from sbox.metrics import evaluate_all_metrics
import numpy as np

app = Flask(__name__)
def convert(obj):
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, (np.int32, np.int64, np.float64)):
        return obj.item()
    if isinstance(obj, dict):
        return {k: convert(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [convert(v) for v in obj]
    return obj

@app.route("/")
def home():
    return jsonify({"message": "S-box API aktif!"})

@app.route("/generate/random", methods=["GET"])
def generate_random():
    sbox = random_sbox()
    return jsonify({"sbox": convert(sbox)})

@app.route("/generate/chaos", methods=["GET"])
def generate_chaos():
    sbox = generate_chaos_sbox()
    return jsonify({"sbox": convert(sbox)})

@app.route("/evaluate", methods=["GET", "POST"])
def evaluate():
    if request.method == "GET":
        sbox = request.args.getlist("sbox", type=int)
        if not sbox:
            return jsonify({
                "message": "This endpoint accepts POST with JSON {\"sbox\": [...]}.",
                "example_query": "/evaluate?sbox=0&sbox=1&...",
                "example_post": {"sbox": [0,1,2,3]}
            }), 200
    else:
        try:
            data = request.get_json(silent=True)
        except Exception:
            data = None

        if not data or "sbox" not in data:
            return jsonify({"error": "S-box tidak ditemukan in JSON body"}), 400

        sbox = data["sbox"]
    try:
        sbox_list = list(sbox)
        sbox_list = [int(x) for x in sbox_list]
    except Exception:
        return jsonify({"error": "Invalid sbox format; must be list of integers"}), 400

    results = evaluate_all_metrics(sbox_list)
    return jsonify(convert(results))

if __name__ == "__main__":
    app.run(debug=True)
