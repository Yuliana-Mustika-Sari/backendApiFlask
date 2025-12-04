import random

def random_sbox():
    sbox = list(range(256))
    random.shuffle(sbox)
    return sbox