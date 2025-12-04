import numpy as np

def generate_chaos_sbox(size=256, seed=42):
    rng = np.random.default_rng(seed)
    x = rng.random(size)
    x_scaled = (x * size).astype(int)

    unique_vals = np.unique(x_scaled)
    sbox = [int(v) for v in unique_vals.tolist()]

    while len(sbox) < size:
        sbox.append(len(sbox))
    return sbox

generate_chaotic_sbox = generate_chaos_sbox