"""Exact binary spans and the two coefficient-filtration embeddings."""
def coefficients(polys, D):
    return [int(f[j]) % 2 for f in polys for j in range(D + 1)]

def embedding(row, D, nextD, shift=0):
    N = len(row) // (D + 1)
    return [0 if j < shift or j - shift > D else row[k * (D + 1) + j - shift] for k in range(N) for j in range(nextD + 1)]

def bits(row):
    return sum((int(c) % 2 << j for j, c in enumerate(row)))

def binary_span(rows, target=None):
    basis = {}
    for i, row in enumerate(rows):
        v = bits(row)
        comb = 1 << i
        while v:
            p = v.bit_length() - 1
            if p not in basis:
                basis[p] = (v, comb)
                break
            a, b = basis[p]
            v ^= a
            comb ^= b
    if target is None:
        return len(basis)
    v = bits(target)
    comb = 0
    while v:
        p = v.bit_length() - 1
        if p not in basis:
            return None
        a, b = basis[p]
        v ^= a
        comb ^= b
    return comb
