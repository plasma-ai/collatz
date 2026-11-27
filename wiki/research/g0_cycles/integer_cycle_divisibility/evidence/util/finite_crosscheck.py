"""Separate direct small-domain enumeration of shell and block words, and an exact wide-spread norm control."""
import itertools
import json
import math
import sympy as sp
from word_arithmetic import orbit, rho, sfree
from shell_reconstruction import cell, word

def main():
    cells = patterns = 0
    for K in range(3, 17):
        for A in range(K + 1, 2 * K):
            D = 2 ** A - 3 ** K
            if D <= 1 or math.gcd(A, K) != 1:
                continue
            C, rs, _ = cell(A, K)
            cells += 1
            for a, b, c, d in itertools.combinations(range(K + 1), 4):
                if a == 0 and d == K:
                    continue
                S = set(range(a, b)) | set(range(c, d))
                _, _, raw = word(A, K, S, C, rs)
                patterns += 1
                if not raw.numerator % D:
                    raise ValueError('Failed exact obligation: raw.numerator % D')
            for a, b, c, d in itertools.combinations(range(1, K), 4):
                S = set(range(a)) | set(range(b, c)) | set(range(d, K))
                _, _, raw = word(A, K, S, C, rs)
                patterns += 1
                if not raw.numerator % D:
                    raise ValueError('Failed exact obligation: raw.numerator % D')
    print(json.dumps(dict(direct_shell_cells=cells, patterns=patterns)))
    hits = []
    checks = 0
    for K in range(2, 81):
        A = (3 ** K).bit_length()
        L = A - K
        D = 2 ** A - 3 ** K
        for k1 in range(1, K):
            k2 = K - k1
            for l1 in range(1, L):
                l2 = L - l1
                qs = tuple(range(k1)) + tuple(range(k1 + l1, k1 + l1 + k2))
                rr = rho(A, qs)
                V = 2 ** (k2 + l1) * (2 ** l2 - 1) + 3 ** k2 * (2 ** l1 - 1)
                if not rr + D == 2 ** k1 * V:
                    raise ValueError('Failed exact obligation: rr + D == 2 ** k1 * V')
                checks += 1
                if rr % D == 0:
                    hits.append((A, K, k1, l1, k2, l2))
    if not hits == [(4, 2, 1, 1, 1, 1)]:
        raise ValueError('Failed exact obligation: hits == [(4, 2, 1, 1, 1, 1)]')
    print(json.dumps(dict(direct_block_checks=checks, hits=hits)))
    A, K = (13, 8)
    qs = (0, 1, 2, 3, 4, 7, 9, 11)
    oo = orbit(A, qs)
    yy = [oo[q] for q in qs]
    coeff = [0] * K
    for i, q in enumerate(qs):
        e = A * (K - 1 - i) + K * q
        coeff[e % K] += 2 ** (e // K)
    X = sp.Symbol('X')
    norm = sfree(sp.resultant(X ** K - 2, sum((c * X ** i for i, c in enumerate(coeff))), X), primes=(2,))
    if not norm == 1217 < 2 ** A - 3 ** K:
        raise ValueError('Failed exact obligation: norm == 1217 < 2 ** A - 3 ** K')
    if not max(yy) / min(yy) > 4:
        raise ValueError('Failed exact obligation: max(yy) / min(yy) > 4')
    print(json.dumps(dict(norm_spread_control=dict(A=A, K=K, qs=qs, odd_norm=norm, spread=str(max(yy) / min(yy))))))

def output_path(name):
    path = Path(__file__).resolve().parents[1] / 'output' / name
    path.parent.mkdir(parents=True, exist_ok=True)
    return path
