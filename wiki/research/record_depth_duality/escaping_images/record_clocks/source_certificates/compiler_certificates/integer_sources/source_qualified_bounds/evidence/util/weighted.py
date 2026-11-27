"""Certified first test. Integer LLL transform and rational sphere enumeration.

All minimization/pruning predicates are exact. Floating point is used only
to print ratios, after the integer conclusions have been checked.
"""
from .check_support import need, output_path
from fractions import Fraction as F
from math import isqrt
import json
import sys
from flint import fmpz_mat
from .native import register, original

def kernel(Q):
    m, n = (len(Q), len(Q[0]))
    raw = fmpz_mat([[int(i == j) for i in range(n)] + [2 ** 60 * Q[i][j] for i in range(m)] for j in range(n)])
    reduced, trans = raw.lll(transform=True)
    need(trans * raw == reduced and abs(int(trans.det())) == 1, 'trans * raw == reduced and abs(int(trans.det())) == 1')
    zero, nonzero = ([], [])
    for i in range(n):
        row = [int(reduced[i, j]) for j in range(n + m)]
        (zero if not any(row[n:]) else nonzero).append(row)
    need(fmpz_mat(Q).rank() == len(nonzero), 'fmpz_mat(Q).rank() == len(nonzero)')
    need(fmpz_mat([row[n:] for row in nonzero]).rank() == len(nonzero), 'fmpz_mat([row[n:] for row in nonzero]).rank() == len(nonzero)')
    B = [row[:n] for row in zero]
    need(all((sum((c[j] * row[j] for j in range(n))) == 0 for c in B for row in Q)), 'all((sum((c[j] * row[j] for j in range(n))) == 0 for c in B for row in Q))')
    return B

def gram_schmidt(B, w):
    k = len(B)
    G = [[sum((B[i][t] * B[j][t] * w[t] ** 2 for t in range(len(w)))) for j in range(k)] for i in range(k)]
    mu = [[F(0) for _ in range(k)] for _ in range(k)]
    D = []
    for i in range(k):
        for j in range(i):
            mu[i][j] = (G[i][j] - sum((mu[i][t] * mu[j][t] * D[t] for t in range(j)))) / D[j]
        D.append(G[i][i] - sum((mu[i][t] ** 2 * D[t] for t in range(i))))
        need(D[-1] > 0, 'D[-1] > 0')
    return (mu, D)

def minimum(B, weights):
    w = [F(v) for v in weights]
    mu, D = gram_schmidt(B, w)
    k, n = (len(B), len(B[0]))

    def bill(c):
        return sum((abs(c[j]) * w[j] for j in range(n)))
    best_c = min(B, key=bill)
    best = bill(best_c)
    x = [0] * k
    leaves = 0

    def rec(i, used):
        nonlocal best, best_c, leaves
        cap = best * best - used
        if cap < 0:
            return
        center = -sum((mu[j][i] * x[j] for j in range(i + 1, k)))
        radius2 = cap / D[i]
        radius = isqrt(radius2.numerator // radius2.denominator) + 1
        floor_center = center.numerator // center.denominator
        for z in range(floor_center - radius, floor_center + radius + 2):
            term = D[i] * (F(z) - center) ** 2
            if term > cap:
                continue
            x[i] = z
            if i:
                rec(i - 1, used + term)
            elif any(x):
                leaves += 1
                c = [sum((x[t] * B[t][j] for t in range(k))) for j in range(n)]
                val = bill(c)
                if val < best:
                    best, best_c = (val, c)
        x[i] = 0
    rec(k - 1, F(0))
    return (best, best_c, leaves)

def main(phases):
    e = register(5, [0, 2])
    m, n = (25, 30)
    q = 9 ** 31 - 8 ** 31
    rows = []
    for s in phases:
        word = [e[(s + t) % 31] for t in range(m + n)]
        g = original(word)
        f = [g[j + 1] - g[j] for j in range(n)]
        delta = [word[j + 1] - word[j] for j in range(m + n - 1)]
        Q = [delta[i:i + n] for i in range(m)]
        B = kernel(Q)
        need(len(B) == 5, 'len(B) == 5')
        exact, witness, count = minimum(B, f)
        l1, witness_l1, count_l1 = minimum(B, [1] * n)
        symbolic, witness_sym, count_sym = minimum(B, [F(9, 8) ** j for j in range(n)])
        A = sum((witness[j] * 9 ** j * 8 ** (n - 1 - j) for j in range(n)))
        need(A != 0, 'A != 0')
        coarse = l1 * max(f)
        need(min(f) > 8 ** m, 'min(f) > 8 ** m')
        need(exact > 8 ** m and exact <= coarse, 'exact > 8 ** m and exact <= coarse')
        K = sum((e[(s + j) % 31] * 9 ** (30 - j) * 8 ** j for j in range(31)))
        need((q * g[0] + K) % 8 ** (m + n) == 0, '(q * g[0] + K) % 8 ** (m + n) == 0')
        rows.append(dict(phase=s, source=g[0], min_increment=min(f), weighted_min=int(exact), weighted_witness=witness, l1_min=int(l1), coarse_min=int(coarse), omega_min=str(symbolic), informative_A=A, candidates=[count, count_l1, count_sym], multiplier=(q * g[0] + K) // 8 ** (m + n)))
    path = output_path(__file__)
    with open(path, 'w') as stream:
        json.dump(rows, stream, indent=2)
