from bootstrap import OUTPUT

"""Exact first tests for growing local-word fixed-point projection.

Finite identities only; the claim pages contain the asymptotic arguments.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import gmpy2 as g
from gmpy2 import mpz, mpq
import gap_source as sgr
HERE = Path(__file__).resolve().parent

def arc(word, a, b):
    P, B, F = (mpz(1), mpz(0), 0)
    for e in word[a:b]:
        P *= 3
        B = 3 * B + (mpz(1) << F)
        F += e
    return (P, B, F)

def shift(word, a, b):
    P, B, F = arc(word, a, b)
    M = (mpz(1) << F) - P
    r = b - a
    if not (M and g.gcd(M, 6) == 1 and (g.gcd(B, 6) == 1)):
        raise ArithmeticError('exact obligation at source line 30')
    if not abs(M) < mpz(1) << 3 * r:
        raise ArithmeticError('exact obligation at source line 31')
    if not 0 < B < mpz(1) << 3 * r:
        raise ArithmeticError('exact obligation at source line 32')
    return (M, B)

def structural():
    stats = Counter()
    examples = []
    for seed in (10, 27, 2473):
        w, _ = sgr.mixed_word(seed)
        src = sgr.literal(w)
        K, D = (src['K'], src['D'])
        aa = {K - 1: mpq(-1, 3)}
        for i in range(K - 2, K - 130, -1):
            aa[i] = ((mpz(1) << w[i]) * aa[i + 1] - 1) / 3
        for f, af in aa.items():
            if not af.denominator == mpz(3) ** (K - f):
                raise ArithmeticError('exact obligation at source line 48')
            stats['exact_pullback_denominators'] += 1
        for a in (0, 3, 29, K // 2, K - 100):
            for r in (1, 2, 3, 4, 5, 8, 16, 32, 64):
                M, B = shift(w, a, a + r)
                for f in (K - 1, K - 2, K - 5, K - 17, K - 65, K - 128):
                    af = aa[f]
                    beta = M * af - B
                    if not (beta and beta.denominator == mpz(3) ** (K - f)):
                        raise ArithmeticError('exact obligation at source line 56')
                    if not sgr.val(beta.numerator, 3) == 0:
                        raise ArithmeticError('exact obligation at source line 57')
                    z = M * src['n'][f] - B * D
                    delta = mpq(z, D) - beta
                    precision = w[-1] + src['P'][K - 1] - src['P'][f]
                    if not (delta and sgr.val(delta.numerator, 2) == precision):
                        raise ArithmeticError('exact obligation at source line 61')
                    bound = (64 * abs(M) + abs(B)) * mpz(3) ** (K - f)
                    if not abs(beta.numerator) <= bound:
                        raise ArithmeticError('exact obligation at source line 64')
                    if bound < mpz(1) << precision:
                        if not sgr.val(z, 2) == sgr.val(beta.numerator, 2):
                            raise ArithmeticError('exact obligation at source line 66')
                        stats['binary_reset_certificates'] += 1
                    stats['nonaligned_shift_checks'] += 1
                    J = src['h'][f]
                    if r * 1000 <= J and (K - 1 - f) * 250 < J:
                        stats['theorem_geometry_checks'] += 1
                        if not sgr.val(z, 2) <= 3 * r + 2 * (K - f) + 7:
                            raise ArithmeticError('exact obligation at source line 72')
                        if len(examples) < 6:
                            examples.append(dict(seed=seed, f=f, a=a, r=r, J=J, M=str(M), B=str(B), binary_valuation=sgr.val(z, 2)))
    return dict(stats=dict(stats), examples=examples)

def fiber():
    word = [1] * 60
    word[0:4] = sgr.BLOCKS[1]
    free = (3, 6, 9, 12)
    for j in free:
        word[4 * j:4 * j + 4] = sgr.BLOCKS[0]
    word.append(97 - sum(word))
    a, b, f = (0, 7, 35)
    M, B = shift(word, a, b)
    rows = []
    source = None
    for choices in product(range(4), repeat=4):
        w = list(word)
        for j, choice in zip(free, choices):
            w[4 * j:4 * j + 4] = sgr.BLOCKS[choice]
        ss = sgr.literal(w)
        if not shift(w, a, b) == (M, B):
            raise ArithmeticError('exact obligation at source line 99')
        rows.append(M * ss['n'][f] - B * ss['D'])
        source = ss
    if not source is not None:
        raise ArithmeticError('exact obligation at source line 102')
    SS = {j: sgr.esum(source, f, 4 * j) for j in free}
    dd = {j: (f - 4 * j) % source['K'] for j in free}
    checked = 0
    for u in range(0, 61, 2):
        for v in range(0, 49, 2):
            exposed = {j for j in free if SS[j] + 4 <= u or dd[j] <= v}
            modulus = (mpz(1) << u) * mpz(3) ** v
            atoms = Counter((int(z % modulus) for z in rows))
            if not max(atoms.values()) <= 4 ** (len(free) - len(exposed)):
                raise ArithmeticError('exact obligation at source line 111')
            checked += 1
    return dict(K=source['K'], E=source['E'], f=f, word=word, conditioned_word=[a, b], M=str(M), B=str(B), free_blocks=free, completions=len(rows), joint_thresholds=checked)

def alias():
    w, _ = sgr.mixed_word(10)
    src = sgr.literal(w)
    a, b, c, d = (14801, 14803, 3, 4)
    M, B = shift(w, c, d)
    if not mpq(B, M) == -1:
        raise ArithmeticError('exact obligation at source line 123')
    P, C, F = arc(w, a, b)
    if not mpq(C, (mpz(1) << F) - P) == mpq(B, M):
        raise ArithmeticError('exact obligation at source line 125')
    width = src['h'][b] - src['h'][c]
    tri = {a: -(mpz(1) << width) + 1, b: (mpz(1) << width) - 2, c: mpz(1)}
    T = sgr.bounded(tri, (d, c), -2, 1)
    lam = mpq(5 * (mpz(1) << width) - 14, 4)
    z = sum((co * src['n'][i] for i, co in T.items()))
    residual = src['n'][a] + src['D']
    if not mpq(z, src['D']) == lam * mpq(residual, src['D']):
        raise ArithmeticError('exact obligation at source line 132')
    if not sgr.strip(z) == sgr.strip(lam.numerator) * sgr.strip(residual):
        raise ArithmeticError('exact obligation at source line 133')
    if not sgr.strip(lam.numerator) >= 1:
        raise ArithmeticError('exact obligation at source line 134')
    return dict(labels=[a, b, c, d], surviving_height=src['h'][a], shift_word=[c, d], shift=str(mpq(B, M)), exact_norm_factorization=True, original_strict=bool(sgr.strip(z) < src['D']), residual_strict=bool(sgr.strip(residual) < src['D']))
