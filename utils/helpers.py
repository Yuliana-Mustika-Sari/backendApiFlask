def chunk_bits(value, bits=8):
    return [(value >> i) & 1 for i in range(bits)]
