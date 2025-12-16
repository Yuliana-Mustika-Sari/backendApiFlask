const BASE_URL = "http://127.0.0.1:5000";

/* Utility */
function showError(id, err) {
    document.getElementById(id).textContent = "Error: " + err;
}

/* ========================================================= */
/* Generate & Evaluate (128 pair) */
/* ========================================================= */
document.getElementById("btn-generate-eval").onclick = async () => {
    const K = document.getElementById("input-k").value;

    try {
        const res = await fetch(`${BASE_URL}/generate_and_evaluate?k=${K}`);
        const data = await res.json();

        document.getElementById("gen-eval-result").textContent =
            JSON.stringify(data, null, 2);

    } catch (e) {
        showError("gen-eval-result", e);
    }
};


/* ========================================================= */
/* Generate Affine Variants (128 affine) */
/* ========================================================= */
document.getElementById("btn-generate-affine").onclick = async () => {
    try {
        const res = await fetch(`${BASE_URL}/generate/affine?k=128`);
        const data = await res.json();

        document.getElementById("affine-result").textContent =
            JSON.stringify(data, null, 2);

    } catch (e) {
        showError("affine-result", e);
    }
};


/* ========================================================= */
/* Generate Random S-box */
/* ========================================================= */
document.getElementById("btn-generate-random").onclick = async () => {
    try {
        const res = await fetch(`${BASE_URL}/generate/random`);
        const data = await res.json();

        document.getElementById("random-sbox").textContent =
            JSON.stringify(data, null, 2);

    } catch (e) {
        showError("random-sbox", e);
    }
};


/* ========================================================= */
/* Evaluate S-box */
/* ========================================================= */
document.getElementById("btn-evaluate").onclick = async () => {
    const raw = document.getElementById("sbox-input").value;

    const arr = raw
        .split(",")
        .map(x => x.trim())
        .filter(x => x !== "");

    try {
        const res = await fetch(`${BASE_URL}/evaluate`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ sbox: arr })
        });

        const data = await res.json();

        document.getElementById("evaluate-result").textContent =
            JSON.stringify(data, null, 2);

    } catch (e) {
        showError("evaluate-result", e);
    }
};


/* ========================================================= */
/* Send Ciphertext */
/* ========================================================= */
document.getElementById("btn-send-cipher").onclick = async () => {
    const text = document.getElementById("ciphertext-input").value;

    try {
        const res = await fetch(`${BASE_URL}/input/ciphertext`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ ciphertext: text })
        });

        const data = await res.json();

        document.getElementById("ciphertext-result").textContent =
            JSON.stringify(data, null, 2);

    } catch (e) {
        showError("ciphertext-result", e);
    }
};
