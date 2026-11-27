from __future__ import annotations

from math import gcd

from .core import det, v2


def sampled_cert(S, T, E, idx):
    n = (len(idx) + 1) // 2
    m0 = []
    m1 = []
    for i in range(n):
        R = S[idx[i + n - 1]]
        a = [E[idx[i + j]] * 3 ** (R - S[idx[i + j]]) for j in range(n)]
        m0.append(a)
        m1.append([x + 3**R for x in a])
    b = det(m0)
    a = det(m1) - b
    g = gcd(a, b)
    if not g:
        return None
    A, B = a // g, b // g
    W = [T[t] for t in idx]
    return {
        'idx': idx,
        'n': n,
        'W': W,
        'A': str(A),
        'B': str(B),
        'V': n * W[n - 1] - v2(g),
        'H': (abs(A) + abs(B)).bit_length(),
        'raw_val': n * W[n - 1],
        'g2': v2(g),
        'pred_g2': (n - 1) * W[n - 2],
        'content_bits': g.bit_length(),
    }


def greedy(T, N):
    idx = [0, 1]
    for j in range(2, N):
        last = T[idx[-1]] - T[idx[-2]]
        i = idx[-1] + 1
        while T[i] - T[idx[-1]] <= last:
            i += 1
        idx.append(i)
    return idx
