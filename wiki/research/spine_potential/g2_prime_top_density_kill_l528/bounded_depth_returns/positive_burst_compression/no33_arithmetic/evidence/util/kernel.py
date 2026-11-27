"""Exact modular determinants of weighted coefficient subsequences."""
from checks import require

def det_mod(matrix, prime):
    a = [r[:] for r in matrix]
    out = 1
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = (a[pivot], a[j])
            out = -out
        value = a[j][j]
        out = out * value % prime
        inv = pow(value, -1, prime)
        for i in range(j + 1, len(a)):
            mul = a[i][j] * inv % prime
            for k in range(j, len(a)):
                a[i][k] = (a[i][k] - mul * a[j][k]) % prime
    return out % prime


def weighted_kernel():
    prime = 1000003
    q = 8 * pow(9, -1, prime) % prime
    rows = []
    for N in (2, 4, 8, 16, 32):
        matrix = [[(-1) ** (N * n + r).bit_count() * pow(q, (N * n + r) ** 2, prime) % prime for r in range(N)] for n in range(N)]
        value = det_mod(matrix, prime)
        want = 1
        for n in range(N):
            want = want * (-1) ** n.bit_count() * pow(q, N * N * n * n, prime) % prime
        for r in range(N):
            want = want * (-1) ** r.bit_count() * pow(q, r * r, prime) % prime
        bases = [pow(q, 2 * N * r, prime) for r in range(N)]
        for r in range(N):
            for s in range(r):
                want = want * (bases[r] - bases[s]) % prime
        require(value == want and value != 0, 'value == want and value != 0')
        rows.append({'dyadic_level_width': N, 'rank': N, 'det_mod_1000003': value})
    return rows
