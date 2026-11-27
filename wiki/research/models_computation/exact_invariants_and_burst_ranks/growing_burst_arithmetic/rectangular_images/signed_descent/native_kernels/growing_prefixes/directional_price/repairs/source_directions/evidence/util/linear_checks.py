"""Exact finite arithmetic; every obligation remains active under python -O."""
from checks import require
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import random
import json
from flint import fmpz_mat, fmpq_mat
from windows import weak_pade_slack, bm_profile

def direct_pade(e, L):
    seq = e[1:]
    for delta in range(L + 3):
        M = delta + L + 3
        mat = [[seq[k - i] for i in range(1, delta + 1)] for k in range(delta, M)]
        rhs = [-seq[k] for k in range(delta, M)]
        if not delta:
            if not any(rhs):
                return True
            continue
        A = fmpz_mat(mat)
        Aug = fmpz_mat([a + [b] for a, b in zip(mat, rhs)])
        if A.rank() == Aug.rank():
            return True
    return False

def shift_bound():
    rng = random.Random(8675309)
    tests = 0
    for N, L, r in ((12, 6, 1), (18, 8, 2), (24, 10, 3)):
        for _ in range(20):
            e = [rng.randrange(2) for _ in range(N + L + 1)]
            w = [rng.randrange(-3, 4) for _ in range(N + 1)]
            W = fmpz_mat([[e[j + s] for j in range(1, N + 2)] for s in range(L)])
            if W.rank() != L:
                continue
            v = fmpq_mat([[x] for x in w])
            h = fmpq_mat(W * W.transpose()).inv() * fmpq_mat(W) * v
            z = v - fmpq_mat(W).transpose() * h
            delta2 = sum((F(str(z[j, 0])) ** 2 for j in range(N + 1)))
            n = N + 1 - r
            rows = [[e[j + s] for j in range(1, n + 1)] for s in range(L + r)]
            rows += [w[i:i + n] for i in range(r + 1)]
            A = fmpz_mat(rows)
            if A.rank() != len(rows):
                continue
            volume2 = int((A * A.transpose()).det())
            require(1 <= volume2 <= F(N + 1) ** (L + r) * delta2 ** (r + 1), '1 <= volume2 <= F(N + 1) ** (L + r) * delta2 ** (r + 1)')
            tests += 1
    return tests
