"""Exact first-discrepancy lifts and the leading-Hankel recurrence consumer."""
from kernel_support import CHECKER, OUT, need
from pathlib import Path
from fractions import Fraction as F
import itertools
import json
import random
import sys
from flint import fmpz_mat, fmpq_mat
from kernel_tests import kernel, price
HERE = Path(__file__).resolve().parents[1]
REPO = next((p for p in HERE.parents if (p / 'pyproject.toml').exists()))
ARITH = REPO / 'wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/util'
WINDOWS = REPO / 'wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/windows'
sys.path.insert(0, str(ARITH))
sys.path.insert(0, str(WINDOWS / 'util'))
import balanced
from codewords import codes
from tools import Checker
balanced.m.CHECKER = CHECKER
A, B, d = (balanced.A, balanced.B, balanced.D)
M, c0 = (A - B, balanced.C)
sys.set_int_max_str_digits(0)

def triangular(bits, w, D, p):
    diff = [bits[j + p] - bits[j] for j in range(len(bits) - p)]
    q = next((j for j, x in enumerate(diff) if x), len(diff))
    need(w - 1 <= q <= D - p, 'repair_tests.py: w - 1 <= q <= D - p')
    E = fmpz_mat([[bits[i + j] for i in range(D + 1)] for j in range(w)])
    J = fmpz_mat(D + 1, w)
    for i in range(w):
        J[q - w + 1 + i + p, i] = 1
        J[q - w + 1 + i, i] = -1
    T = E * J
    need(abs(int(T.det())) == 1, 'repair_tests.py: abs(int(T.det())) == 1')
    Ti = T.inv()
    need(all((Ti[i, j].denominator == 1 for i in range(w) for j in range(w))), 'repair_tests.py: all((Ti[i, j].denominator == 1 for i in range(w) for j in range(w)))')
    Ti = fmpz_mat([[int(Ti[i, j]) for j in range(w)] for i in range(w)])
    R = J * Ti
    Iw = fmpz_mat([[int(i == j) for j in range(w)] for i in range(w)])
    need(E * R == Iw, 'repair_tests.py: E * R == Iw')
    P = fmpz_mat([[int(i == j) for j in range(D + 1)] for i in range(D + 1)]) - R * E
    need(E * P == fmpz_mat(w, D + 1), 'repair_tests.py: E * P == fmpz_mat(w, D + 1)')
    need(P.rank() == D + 1 - w and P * P == P, 'repair_tests.py: P.rank() == D + 1 - w and P * P == P')
    H = max((sum((abs(int(P[i, j])) for i in range(D + 1))) for j in range(D + 1)))
    need(H <= 1 + w * 2 ** w, 'repair_tests.py: H <= 1 + w * 2 ** w')
    return {'w': w, 'D': D, 'p': p, 'first_discrepancy': q, 'attained_generator_price': H, 'proved_price_bound': 1 + w * 2 ** w}

def hankel(seq, n):
    return fmpz_mat([[seq[i + j] for j in range(n)] for i in range(n)])

def kronecker_check(seq, r):
    """Check the determinant identity at the first failure, when available."""
    H = hankel(seq, r)
    if H.det() == 0:
        return 0
    gam = [F(-int(x.numerator), int(x.denominator)) for x in list(H.inv() * fmpz_mat([[seq[i + r]] for i in range(r)]))] + [F(1)]
    residual = [sum((gam[k] * seq[j + k] for k in range(r + 1))) for j in range(len(seq) - r)]
    need(all((x == 0 for x in residual[:r])), 'repair_tests.py: all((x == 0 for x in residual[:r]))')
    first = next((j for j in range(r, len(residual)) if residual[j]), None)
    if first is None:
        return 0
    n = first + r
    m = n + 1 - r
    if 2 * m - 1 > len(seq):
        return 0
    k = m - r
    expect = F(int(H.det())) * residual[first] ** k * (-1) ** (k * (k - 1) // 2)
    need(int(hankel(seq, m).det()) == expect != 0, 'repair_tests.py: int(hankel(seq, m).det()) == expect != 0')
    return 1

def original(bits):
    saved = balanced.source_test(bits, replay=True)
    reserves = [9] + [r for bit in bits for r in ((9, 10) if bit else (10, 9))] + [9]
    src = balanced.m.make_source(reserves, ['A'] * (len(reserves) - 1))
    zs = [8 ** r * (t // 3) for r, t in zip(reserves[1:], src['ts'][1:])]
    values = [M * (z // 2 ** 27) + c0 for z in zs[::2]]
    need(all((B * values[i + 1] == A * values[i] + M * d * bit for i, bit in enumerate(bits))), 'repair_tests.py: all((B * values[i + 1] == A * values[i] + M * d * bit for i, bit in enumerate(bits)))')
    need(values[0] + d < 7 * M * int(saved['R']), "repair_tests.py: values[0] + d < 7 * M * int(saved['R'])")
    return (saved, values)

def native_check(bits, saved=None):
    actual, Y = original(bits)
    if saved is not None:
        need(actual == saved, 'repair_tests.py: actual == saved')
    checked = []
    for w in range(1, min(13, len(bits) // 2)):
        E = [[bits[i + j] for i in range(w + 1)] for j in range(w)]
        aug = fmpz_mat([Y[:w + 1]] + E)
        hy = int(hankel(Y, w + 1).det())
        need(int(aug.det()) * (M * d) ** w == B ** w * hy, 'repair_tests.py: int(aug.det()) * (M * d) ** w == B ** w * hy')
        K, rank = kernel(E)
        member = all((sum((int(K[i, j]) * Y[j] for j in range(w + 1))) == 0 for i in range(K.nrows())))
        need(not member or hy == 0, 'repair_tests.py: not member or hy == 0')
        if rank == w:
            need(member == (hy == 0), 'repair_tests.py: member == (hy == 0)')
        forced = []
        for i in range(K.nrows()):
            cc = [int(K[i, j]) for j in range(w + 1)]
            zz = sum((c * y for c, y in zip(cc, Y)))
            need(zz % B ** w == 0, 'repair_tests.py: zz % B ** w == 0')
            if zz:
                H = sum(map(abs, cc))
                need(H * A ** w * (Y[0] + d) >= B ** (2 * w), 'repair_tests.py: H * A ** w * (Y[0] + d) >= B ** (2 * w)')
                forced.append(H.bit_length())
        checked.append({'w': w, 'membership': member, 'native_Hankel_nonzero': hy != 0, 'nonzero_kernel_price_bits': forced})
    return {'source': actual, 'digits': bits, 'source_atom_numerator': 4, 'source_atom_denominator': str(int(actual['R']) ** 2), 'Y0': str(Y[0]), 'tests': checked}

def main():
    rng = random.Random(279102)
    tri = []
    for w in (4, 8, 12, 24):
        p = w - 1
        base = [rng.randrange(2) for _ in range(p)]
        for q in (w - 1, w, 2 * w):
            bits = [base[i % p] for i in range(5 * w)]
            bits[p + q] ^= 1
            for i in range(p + q + 1, len(bits)):
                bits[i] = (i % (p + 1) == 0) ^ (i % (p + 2) == 0) ^ bool(rng.randrange(2))
            tri.append(triangular(list(map(int, bits)), w, 3 * w, p))
    tests = 0
    for seq in itertools.product((0, 1), repeat=12):
        for r in (1, 2, 3):
            tests += kronecker_check(seq, r)
    for _ in range(100):
        seq = [rng.randrange(-10, 11) for _ in range(30)]
        for r in range(1, 7):
            tests += kronecker_check(seq, r)
    fixed = [int(i % 7 in (0, 2, 3)) for i in range(100)]
    for i in range(29, 100):
        fixed[i] = int((i % 8 in (1, 4)) ^ (i % 9 in (2, 5)))
    fixed[28] ^= 1
    native = [native_check(fixed)]
    native[0]['triangular_tests'] = [triangular(fixed, w, 3 * w, 7) for w in (10, 12, 16, 20)]
    source_value = int(native[0]['Y0']) + d
    for row in native[0]['triangular_tests']:
        ww, DD, HH = (row['w'], row['D'], row['attained_generator_price'])
        need(HH * A ** DD * source_value >= B ** (ww + DD), 'repair_tests.py: HH * A ** DD * source_value >= B ** (ww + DD)')
        row['unchanged_source_margin_positive'] = False
    for item in json.loads((WINDOWS / 'assets/actual_sources.json').read_text()):
        bits = codes(640)[item['code']][:item['L']]
        result = native_check(bits, item['source'])
        result['code'] = item['code']
        native.append(result)
    out = {'triangular': tri, 'exact_Hankel_first_failure_checks': tests, 'native': native}
    (OUT / 'repair_tests.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({'triangular_cases': len(tri), 'Hankel_identity_checks': tests, 'complete_originals': len(native), 'source_prices_positive': False}))
