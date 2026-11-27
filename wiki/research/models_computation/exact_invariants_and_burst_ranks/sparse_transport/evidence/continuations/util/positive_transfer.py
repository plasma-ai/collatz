"""Exact first tests of PA, unchanged-source transfers, and the entropy claim.

Author finite evidence; no infinite occupation bound is asserted.
"""

from __future__ import annotations

import random
from fractions import Fraction as F
from itertools import product

from codes.util.positive import positive_pair
from codes.util.windows import run_path

from .common import require

C = 16679
BETA = F(C * 2**19, 3**19 - 2**30)


def norm(v):
    return sum(x * x for x in v)


def shortest(h, m):
    u, v = ((1, h), (0, m))
    while True:
        if norm(v) < norm(u):
            u, v = (v, u)
        dot = sum((a * b for a, b in zip(u, v)))
        if 2 * abs(dot) <= norm(u):
            break
        q = (2 * dot + norm(u)) // (2 * norm(u))
        v = tuple((b - q * a for a, b in zip(u, v)))
    return u


def pa_exhaustive():
    rows = []
    for V in range(1, 11):
        m = 2**V
        mixed = generic = 0
        for h in range(m):
            least = min(a + h * a % m for a in range(1, m + 1))
            u = shortest(h, m)
            require((h * u[0] - u[1]) % m == 0, 'shortest belongs to lattice')
            require(3 * norm(u) ** 2 <= 4 * m * m, 'two-dimensional lattice bound')
            require(u[0] != 0, 'shortest not vertical')
            if u[0] < 0:
                u = tuple(-x for x in u)
            if least * least <= 16 * m:
                generic += 1
            else:
                mixed += 1
                r, negp = u
                require(negp < 0, 'PA(c) mixed shortest vector')
                require(least * max(r, -negp) <= 4 * m, 'PA(c) positive-segment bound')
            a, b = positive_pair(h, m)
            require(
                a > 0 and b >= 0 and ((h * a - b) % m == 0), 'candidate feasibility'
            )
            require(a + b >= least, 'candidate not assumed optimal')
        rows.append(
            {
                'V': V,
                'residues': m,
                'first_alternative': generic,
                'mixed_alternative': mixed,
            }
        )
    return rows


def repetition_checks():
    rng = random.Random(73)
    rows = []
    require(C * 2**19 < 100 * (3**19 - 2**30), '100-shift contracts relative to growth')
    for trial in range(60):
        prefix = [rng.randint(19, 25) for _ in range(rng.randrange(5))]
        period = [rng.randint(19, 25) for _ in range(rng.randint(1, 4))]
        n = rng.randint(1, 8)
        code = prefix + (period * (2 + n // len(period)))[: len(period) + n]
        z0, rank, zs = run_path(code, full_words=True)
        i, j = (len(prefix), len(prefix) + len(period))
        require(code[i : i + n] == code[j : j + n], 'specified repeated factor')
        MW = sum(k + 11 for k in code[j : j + n])
        Kj, Mj = (sum(code[:j]), sum(k + 11 for k in code[:j]))
        require(
            zs[j] > zs[i] and (zs[j] - zs[i]) % 2**MW == 0,
            'same block gives positive lattice difference',
        )
        require(
            (zs[j] + 100) * 2**Mj < (z0 + 100) * 3**Kj,
            'stronger unchanged-source envelope',
        )
        require(
            (z0 + 100) * 3**Kj > 2 ** (Mj + MW), 'repetition reserve without extra bit'
        )
        require(256 * rank * 3**Kj > 2 ** (Mj + MW), 'unchanged original-rank transfer')
        rows.append(
            {
                'prefix': prefix,
                'period': period,
                'repeated_length': n,
                'original_rank_bits': rank.bit_length(),
            }
        )
    return rows


def entropy_counterexample():
    word = []
    rows = []
    for m in range(1, 7):
        for bits in product((19, 20), repeat=m):
            word.extend(bits)
        S = len(word)
        word.extend([19] * (2 * S))
        i, j, n = (S, S + 1, S)
        require(
            word[i : i + n] == word[j : j + n],
            'long identical factors in full-language construction',
        )
        lower = 30 * n - j
        require(lower > 0, 'exact increasing reserve surplus')
        factors = {tuple(word[t : t + m]) for t in range(len(word) - m + 1)}
        require(len(factors) == 2**m, 'all factors of chosen length occur')
        rows.append(
            {
                'm': m,
                'prefix_length': len(word),
                'factors': len(factors),
                'repeat_n': n,
                'reserve_lower_bits': lower,
            }
        )
    return rows


def de_bruijn(n):
    a = [0] * (2 * n + 1)
    sequence = []

    def db(t, p):
        if t > n:
            if n % p == 0:
                sequence.extend(a[1 : p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    return [19 + x for x in sequence]


def cross_shift_checks():
    rows = []
    for n in (3, 4, 5, 6, 7, 8):
        cycle = de_bruijn(n)
        code = cycle + cycle[: n - 1]
        require(
            len(set(tuple(code[t : t + n]) for t in range(2**n))) == 2**n,
            'de Bruijn distinct blocks',
        )
        z0, rank, zs = run_path(code, full_words=False)
        require(
            len(zs) == len(code) + 1, 'one original realizes every shift in finite test'
        )
        rows.append(
            {
                'n': n,
                'distinct_blocks': 2**n,
                'last_first_occurrence': 2**n - 1,
                'source_bits': z0.bit_length(),
                'rank_bits': rank.bit_length(),
            }
        )
    return rows


def residue_of_H(code, bits):
    m = 2**bits
    h = 1
    for k in reversed(code):
        h = (1 + 2 ** (k + 11) * pow(3**k, -1, m) * h) % m
    return h


def positive_transfer_checks():
    rng = random.Random(74)
    rows = []
    for trial in range(40):
        code = [rng.randint(19, 30) for _ in range(18)]
        z0, rank, zs = run_path(code, full_words=False)
        t = rng.randrange(8)
        V = 180
        tail = code[t:]
        require(sum(k + 11 for k in tail) >= V, 'tail determines its residue')
        h = residue_of_H(tail, V)
        a, b = positive_pair(h, 2**V)
        jt = (C - 2048 * zs[t]) * a - C * b
        require(
            jt < 0 and jt % 2**V == 0,
            'target-specific negative integer form on same source',
        )
        Kt = sum(code[:t])
        Mt = sum(k + 11 for k in code[:t])
        require(
            2 ** (V + Mt) < 2048 * (z0 + 100) * 3**Kt * (a + b),
            'all-code positive-form transfer with previous exponent',
        )
        aa, bb = (a, b)
        for k in reversed(code[:t]):
            aa, bb = (3**k * aa, 3**k * aa + 2 ** (k + 11) * bb)
        h0 = residue_of_H(code, V + Mt)
        require(
            (aa * h0 - bb) % 2 ** (V + Mt) == 0,
            'positive recurrence transports the form',
        )
        require(aa == 3**Kt * a, 'positive numerator growth exact')
        require(aa + bb >= 3**Kt * a, 'no cancellation in positive pullback')
        rows.append(
            {
                't': t,
                'K_t': Kt,
                'M_t': Mt,
                'tail_margin_bits': V - (a + b).bit_length(),
                'pulled_margin_bits': V + Mt - (aa + bb).bit_length(),
                'source_bits': z0.bit_length(),
            }
        )
    return rows


def tail_interval_checks():
    require(98 < BETA < 99, 'correct tail bound for centers>=19')
    beta26 = F(C * 2**26, 3**26 - 2**37)
    require(0 < beta26 < F(47, 100), 'separate centers>=26 bound')
    rng = random.Random(75)
    rows = []
    for _ in range(20):
        code = [rng.randint(19, 26) for _ in range(10)]
        z0, rank, zs = run_path(code, full_words=False)
        e = BETA
        es = [e]
        for k in reversed(code):
            e = F(2 ** (k + 11), 3**k) * (F(C, 2048) + e)
            require(0 < e <= BETA, 'nested real tail interval')
            es.append(e)
        es.reverse()
        lam = z0 + es[0]
        growth = F(1)
        for t, z in enumerate(zs):
            require(lam * growth == z + es[t], 'lambda identity with exact real carry')
            require(
                (lam * growth).__floor__() == z + es[t].__floor__(),
                'integer guard shifted by real carry',
            )
            if t < len(code):
                growth *= F(3 ** code[t], 2 ** (code[t] + 11))
        rows.append({'code': code, 'tail_carries': [e.__floor__() for e in es]})
    return {'beta19': str(BETA), 'beta26': str(beta26), 'examples': rows}


def run_suite():
    result = {
        'PA': pa_exhaustive(),
        'repetition': repetition_checks(),
        'positive_entropy_counterexample': entropy_counterexample(),
        'cross_shift': cross_shift_checks(),
        'positive_transfer': positive_transfer_checks(),
        'forced_digit_tail': tail_interval_checks(),
    }
    return result
