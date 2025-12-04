import numpy as np

def nonlinearity(sbox):
    """Semakin beragam nilai, dianggap semakin non-linear."""
    unique_vals = len(set(sbox))
    return unique_vals * 2 

def sac(sbox):
    """Mengukur seberapa sering bit berubah antara nilai berurutan."""
    changes = 0
    for i in range(len(sbox)-1):
        changes += bin(sbox[i] ^ sbox[i+1]).count("1")
    return changes / ((len(sbox)-1) * 8)   # nilai 0-1

def differential_uniformity(sbox):
    """Mengukur variasi selisih nilai."""
    diffs = [abs(sbox[i] - sbox[i-1]) for i in range(1, len(sbox))]
    return int(np.mean(diffs))  

def algebraic_degree(sbox):
    """Mengukur kompleksitas berdasarkan bit tertinggi."""
    max_val = max(sbox)
    return len(bin(max_val)) - 2  

def transparency_order(sbox):
    """Semakin random, semakin tinggi TO."""
    variance = np.var(sbox)
    return round(variance, 2)

def correlation_immunity(sbox):
    """Versi simple: semakin banyak pola berulang, nilai makin kecil."""
    repeats = len(sbox) - len(set(sbox))
    return max(0, 5 - repeats)  

def evaluate_all_metrics(sbox):
    return {
        "NL": nonlinearity(sbox),
        "SAC": sac(sbox),
        "DU": differential_uniformity(sbox),
        "AD": algebraic_degree(sbox),
        "TO": transparency_order(sbox),
        "CI": correlation_immunity(sbox),
    }
