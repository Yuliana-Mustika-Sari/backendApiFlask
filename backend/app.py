# ============================================================
# app.py (versi final, diperbaiki & lengkap)
# ============================================================

from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np

from sbox.generator import random_sbox
from sbox.chaos_generator import generate_chaos_sbox
from sbox.metrics import evaluate_all_metrics

# ============================================================
# Flask Setup
# ============================================================
app = Flask(__name__)
CORS(app)

# ============================================================
# Converter numpy -> Python native
# ============================================================
def convert(obj):
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, (np.int32, np.int64, np.float64, np.uint8)):
        return int(obj)
    if isinstance(obj, dict):
        return {k: convert(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [convert(v) for v in obj]
    return obj

@app.get("/")
def home():
    return jsonify({"message": "S-box API aktif!"})


# ============================================================
# Helper — GF(2) Matrix Logic
# ============================================================
def gf2_rank(M):
    M = M.copy().astype(np.uint8)
    rows, cols = M.shape
    r = 0
    for c in range(cols):
        pivot = None
        for i in range(r, rows):
            if M[i, c] == 1:
                pivot = i
                break
        if pivot is None:
            continue
        if pivot != r:
            M[[pivot, r]] = M[[r, pivot]]
        for i in range(rows):
            if i != r and M[i, c] == 1:
                M[i] ^= M[r]
        r += 1
    return r

def random_invertible_binary_matrix(n=8):
    while True:
        M = np.random.randint(0, 2, (n, n), dtype=np.uint8)
        if gf2_rank(M) == n:
            return M


# ============================================================
# Affine Transform — AES Style (A·x ⊕ b)
# ============================================================
def apply_affine(sbox, A, b):
    s = np.array(sbox, dtype=np.uint8)
    out = np.zeros_like(s)

    n = 8  # AES S-box uses 8-bit mapping

    b_vec = np.array([(b >> i) & 1 for i in range(n)], dtype=np.uint8)

    for i, v in enumerate(s):
        inp = np.array([(v >> j) & 1 for j in range(n)], dtype=np.uint8)
        result = (A.dot(inp) % 2) ^ b_vec

        value = 0
        for bit in range(n):
            value |= (int(result[bit]) << bit)

        out[i] = value

    return out


# ============================================================
# Endpoint: Generate Random S-box
# ============================================================
@app.get("/generate/random")
def generate_random_sbox():
    sbox = random_sbox()
    return jsonify({"sbox": convert(sbox)})


# ============================================================
# Endpoint: Generate Chaos S-box
# ============================================================
@app.get("/generate/chaos")
def chaos_sbox():
    sbox = generate_chaos_sbox()
    return jsonify({"sbox": convert(sbox)})


# ============================================================
# Endpoint: Evaluate S-box
# ============================================================
@app.post("/evaluate")
def evaluate_sbox():
    data = request.get_json()
    if not data or "sbox" not in data:
        return jsonify({"error": "Harus ada field 'sbox'!"}), 400

    try:
        sbox = [int(x) for x in data["sbox"]]
    except:
        return jsonify({"error": "S-box harus list integer!"}), 400

    result = evaluate_all_metrics(sbox)
    return jsonify(convert(result))


# ============================================================
# Endpoint: Generate 128 Affine Variants (AES-based)
# Sesuai Jurnal — 128 S-box dan 128 affine (A,b)
# ============================================================
@app.get("/generate/affine")
def generate_affine_batch():
    k = int(request.args.get("k", 128))

    results = []
    for _ in range(k):
        base = random_sbox()  # boleh diganti AES inverse bila ingin 100% jurnal
        A = random_invertible_binary_matrix(8)
        b = np.random.randint(0, 256)

        aff = apply_affine(base, A, b)

        results.append({
            "base_sbox": convert(base),
            "affine_sbox": convert(aff),
            "A": A.tolist(),
            "b": int(b)
        })

    return jsonify({"count": k, "results": results})


# ============================================================
# Endpoint: Generate & Evaluate (128 pair)
# ============================================================
@app.get("/generate_and_evaluate")
def generate_and_eval():
    k = int(request.args.get("k", 128))
    output = []

    for _ in range(k):
        base = random_sbox()
        A = random_invertible_binary_matrix(8)
        b = np.random.randint(0, 256)

        aff = apply_affine(base, A, b)

        eval_base = evaluate_all_metrics(base)
        eval_aff = evaluate_all_metrics(aff)

        output.append({
            "base_sbox": convert(base),
            "affine_sbox": convert(aff),
            "A": A.tolist(),
            "b": int(b),
            "base_eval": convert(eval_base),
            "aff_eval": convert(eval_aff)
        })

    return jsonify({"count": k, "results": output})


# ============================================================
# Optional: Input Ciphertext
# ============================================================
@app.post("/input/ciphertext")
def input_ciphertext():
    data = request.get_json()
    if not data or "ciphertext" not in data:
        return jsonify({"error": "Harus ada field 'ciphertext'!"}), 400

    ct = data["ciphertext"]
    cleaned = "".join(c for c in ct if c.lower() in "0123456789abcdef")

    return jsonify({
        "ciphertext": ct,
        "hex_clean": cleaned,
        "length": len(cleaned)
    })


# ============================================================
# Run Flask
# ============================================================
if __name__ == "__main__":
    app.run(debug=True)
