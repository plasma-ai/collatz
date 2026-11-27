"""Exact radical comparisons and one-arc remainder for L1093; also checks the two-arc endpoint identities."""
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path
from sympy import integer_nthroot

def cell(A, K):
    C = [A * i // K for i in range(K)]
    rs = [A * i % K for i in range(K)]
    inv = pow(A, -1, K)
    tau = [3 ** (K - 1 - r * inv % K) * 2 ** C[r * inv % K] for r in range(K)]
    tau.append(F(3 ** (K - 1), 2))
    return (C, rs, tau)

def word(A, K, S, C, rs):
    bits = [int(r not in S) for r in rs]
    qs = [C[i] + bits[0] - bits[i] for i in range(K)]
    valid = all((qs[i] < qs[i + 1] for i in range(K - 1))) and qs[-1] < A
    raw = sum((3 ** (K - 1 - i) * F(2) ** q for i, q in enumerate(qs)))
    return (qs, valid, raw)

def radical_upper(K, e, bits=40):
    """Exact rational upper bound on 4**(e/K)."""
    B = 2 ** bits
    n, exact = integer_nthroot(2 ** (2 * e + bits * K), K)
    return F(int(n) + (not exact), B)

def exceptional_cells():
    unresolved = []
    comparisons = 0
    for K in range(3, 512):
        A0 = (3 ** K).bit_length()
        for A in (A0 - 1, A0):
            if not K < A < 2 * K or math.gcd(A, K) != 1:
                continue
            D = 2 ** A - 3 ** K
            if abs(D) <= 1:
                continue
            ell = A - K
            Qup = 1 + radical_upper(K, ell) + radical_upper(K, ell - 1)
            comparisons += 1
            if Qup.numerator ** K >= D ** 2 * Qup.denominator ** K:
                unresolved.append((A, K, D))
    if not 3 ** 128 > 2 ** 195:
        raise ValueError('Failed exact obligation: 3 ** 128 > 2 ** 195')
    if not 4 * 9 ** 512 < 10 ** 512:
        raise ValueError('Failed exact obligation: 4 * 9 ** 512 < 10 ** 512')
    if not 4 * 11 ** 3 < 18 ** 3:
        raise ValueError('Failed exact obligation: 4 * 11 ** 3 < 18 ** 3')
    print(json.dumps(dict(exact_comparisons=comparisons, unresolved=unresolved)))
    return unresolved

def one_arcs(A, K):
    C, rs, tau = cell(A, K)
    ell, bnd = (A - K, 2 * K - A)
    D = 2 ** A - 3 ** K
    valid_count = 0
    invalid_hits = []
    for a in range(K):
        for b in range(a + 1, K + 1):
            if (a, b) == (0, K):
                continue
            S = set(range(a, b))
            qs, ok, raw = word(A, K, S, C, rs)
            expected = b == K or a >= bnd
            if not ok == expected:
                raise ValueError((A, K, a, b, qs))
            I = 3 ** (K - 1) + 2 * tau[a] - 2 * tau[b]
            if not (I.denominator == 1 if isinstance(I, F) else True):
                raise ValueError('Failed exact obligation: I.denominator == 1 if isinstance(I, F) else True')
            if not (int(I) % D == 0) == (raw.numerator % D == 0):
                raise ValueError('Failed exact obligation: (int(I) % D == 0) == (raw.numerator % D == 0)')
            if ok:
                valid_count += 1
                if not int(I) % D != 0:
                    raise ValueError((A, K, a, b, qs, raw, I))
            elif int(I) % D == 0:
                invalid_hits.append((a, b, int(I) // D))
    for b in range(1, K):
        for a in range(b + 1, K):
            S = set(range(a, K)) | set(range(b))
            qs, ok, raw = word(A, K, S, C, rs)
            if not ok == (a <= ell):
                raise ValueError((A, K, a, b, qs))
            I = 3 ** (K - 1) + tau[a] - tau[b]
            if not (I % D == 0) == (raw.numerator % D == 0):
                raise ValueError('Failed exact obligation: (I % D == 0) == (raw.numerator % D == 0)')
            if ok:
                valid_count += 1
                if not I % D != 0:
                    raise ValueError((A, K, a, b, qs, raw, I))
            elif I % D == 0:
                invalid_hits.append((a, b, I // D))
    return (valid_count, invalid_hits)

def two_arcs_small(maxA=25):
    checked = 0
    wrapped = 0
    hit = []
    for A in range(3, maxA + 1):
        for K in range(2, A):
            if not K < A < 2 * K or math.gcd(A, K) != 1:
                continue
            D = 2 ** A - 3 ** K
            if abs(D) <= 1:
                continue
            C, rs, tau = cell(A, K)
            for a, b, c, d in itertools.combinations(range(K + 1), 4):
                if a == 0 and d == K:
                    continue
                S = set(range(a, b)) | set(range(c, d))
                qs, ok, raw = word(A, K, S, C, rs)
                if not ok:
                    continue
                I = 3 ** (K - 1) + 2 * (tau[a] - tau[b] + tau[c] - tau[d])
                if not (I % D == 0) == (raw.numerator % D == 0):
                    raise ValueError('Failed exact obligation: (I % D == 0) == (raw.numerator % D == 0)')
                checked += 1
                if I % D == 0:
                    hit.append((A, K, a, b, c, d, qs))
            for a, b, c, d in itertools.combinations(range(1, K), 4):
                S = set(range(a)) | set(range(b, c)) | set(range(d, K))
                qs, ok, raw = word(A, K, S, C, rs)
                if not ok:
                    continue
                I = 3 ** (K - 1) - tau[a] + tau[b] - tau[c] + tau[d]
                if not (I % D == 0) == (raw.numerator % D == 0):
                    raise ValueError('Failed exact obligation: (I % D == 0) == (raw.numerator % D == 0)')
                wrapped += 1
                if I % D == 0:
                    hit.append((A, K, 'wrap', a, b, c, d, qs))
    print(json.dumps(dict(two_linear_arcs_checked=checked, two_cyclic_arcs_wrapped=wrapped, maxA=maxA, hits=hit)))
    if not not hit:
        raise ValueError('Failed exact obligation: not hit')

def output_path(name):
    path = Path(__file__).resolve().parents[1] / 'output' / name
    path.parent.mkdir(parents=True, exist_ok=True)
    return path
