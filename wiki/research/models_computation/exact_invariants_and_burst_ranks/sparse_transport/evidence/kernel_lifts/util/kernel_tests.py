"""Exact saturation and first tests for the trim-kernel supplier."""
from kernel_support import CHECKER, OUT, need
from fractions import Fraction
from math import gcd, log2
from pathlib import Path
import json
import random
from flint import fmpz_mat
HERE = Path(__file__).resolve().parents[1]

def kernel(rows):
    E = fmpz_mat(rows)
    H, T = E.transpose().hnf(transform=True)
    need(H == T * E.transpose(), 'kernel_tests.py: H == T * E.transpose()')
    r = E.rank()
    zero = [i for i in range(H.nrows()) if all((H[i, j] == 0 for j in range(H.ncols())))]
    need(len(zero) == E.ncols() - r, 'kernel_tests.py: len(zero) == E.ncols() - r')
    K = fmpz_mat([[T[i, j] for j in range(T.ncols())] for i in zero])
    if zero:
        K = K.lll()
        need(K * E.transpose() == fmpz_mat(K.nrows(), E.nrows()), 'kernel_tests.py: K * E.transpose() == fmpz_mat(K.nrows(), E.nrows())')
    return (K, r)

def price(rows):
    K, r = kernel(rows)
    basis = sorted([[int(K[i, j]) for j in range(K.ncols())] for i in range(K.nrows())], key=lambda c: sum(map(abs, c)))
    if not basis:
        return {'rank': r, 'upper': 0, 'lower': [0, 1]}
    if len(basis) == 1:
        bound = Fraction(sum(map(abs, basis[0])))
    else:
        U, null = fmpz_mat(rows + basis[:-1]).nullspace()
        need(null == 1, 'kernel_tests.py: null == 1')
        u = [int(U[i, 0]) for i in range(U.nrows())]
        bound = Fraction(abs(sum((x * y for x, y in zip(u, basis[-1])))), max(map(abs, u)))
    return {'rank': r, 'upper': sum(map(abs, basis[-1])), 'lower': [bound.numerator, bound.denominator], 'log2lower': log2(bound) if bound else 0}

def defect_lattice(w, k):
    C = [[int((i - j) % w in (0, 1, 3)) for j in range(w)] for i in range(w)]
    rows = [C[i] + [-int(i == j) for j in range(k)] for i in range(w)]
    K, rank = kernel(rows)
    V = fmpz_mat([[K[i, w + j] for j in range(k)] for i in range(k)])
    need(rank == w and V.det() != 0, 'kernel_tests.py: rank == w and V.det() != 0')
    idx = abs(int(V.det()))
    det = abs(int(fmpz_mat(C).det()))
    need(det % idx == 0, 'kernel_tests.py: det % idx == 0')
    V = V.lll()
    norms = sorted((sum((abs(int(V[i, j])) for j in range(k))) for i in range(k)))
    lower_cubed = Fraction(det, 1) / Fraction(3, 2) ** (k - 1)
    return {'w': w, 'k': k, 'det': det, 'index': idx, 'root_bound': idx ** (1 / k), 'upper_l1': norms[-1], 'log2_proved_lower': log2(lower_cubed) / 3, 'last_norms': norms[-4:]}

def multidefect_tests():
    rng = random.Random(2791001)
    out = []
    for w in (12, 18, 24, 32):
        b = [rng.randrange(2) for _ in range(w)]
        while fmpz_mat([[b[(i + j) % w] for i in range(w)] for j in range(w)]).det() == 0:
            b = [rng.randrange(2) for _ in range(w)]
        D = 3 * w
        for ks in ((1, 2), (1, w // 2), (2, 4, w // 2), (w // 3, w // 2, 2 * w // 3)):
            eps = [b[i % w] for i in range(5 * w)]
            for k in ks:
                eps[D + w - k] ^= 1
            row = {'w': w, 'depths': ks, 'at_3w': price([[eps[i + j] for i in range(D + 1)] for j in range(w)])}
            row['trim_before_defects'] = price([[eps[i + j] for i in range(D - max(ks) + 1)] for j in range(w)])
            out.append(row)
            print(json.dumps(row), flush=True)
    return out

def main():
    out = {'anisotropy': [], 'multidefect': []}
    for w in (12, 24, 48, 72, 96, 128):
        row = defect_lattice(w, w // 2)
        out['anisotropy'].append(row)
        print(json.dumps(row), flush=True)
    out['multidefect'] = multidefect_tests()
    (OUT / 'kernel_tests.json').write_text(json.dumps(out, indent=2) + '\n')
