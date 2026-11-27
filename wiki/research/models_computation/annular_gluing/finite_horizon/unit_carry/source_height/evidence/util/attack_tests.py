"""Source-induction attacks, with exact counterexamples and prefix envelopes."""

import json
from fractions import Fraction
from bisect import bisect_right
from pathlib import Path
from util.source_cells import Word, actual_closure, H, analyse, step, ROOT
from util.source_cells import horizon_rule, orbit_word


def last_strict_power(U, V):
    """Largest integer g such that V*2**g < U, for positive integers U,V."""
    e = U.bit_length() - V.bit_length()
    if U < V << e if e >= 0 else U << -e < V:
        e -= 1
    equality = U == V << e if e >= 0 else U << -e == V
    return e - 1 if equality else e


def envelope(m, mult=3, add=1, collect=False):
    """Earliest observed prefix certifying any allowed rank drop with a free tail."""
    row = analyse(m, 16, mult, add, detail=True)
    A, w, C = (row['As'], row['ws'], list(map(int, row['carries'])))
    ns = list(map(Fraction, row['ns']))
    T, K0 = (row['T'], H(m, 16))
    K = [A[t] + H(ns[t], 16) for t in range(T + 1)]
    js = [bisect_right(A, k) - 1 for k in K]
    p, d = (m.numerator, m.denominator) if isinstance(m, Fraction) else (m, 1)
    thresholds = [None] + [
        last_strict_power(p**10 << 19 * t, (mult**t * p + C[t] * d) ** 10)
        for t in range(1, T + 1)
    ]
    maxima = []
    for t in range(T + 1):
        z = w[t]
        part = []
        for j in range(t, len(w)):
            z = max(z, w[j])
            part.append(z)
        maxima.append(part)
    for ell in range(1, len(A)):
        mu0 = maxima[0][min(ell, js[0])]
        for t in range(1, min(ell, T) + 1):
            observed = maxima[t][min(ell, js[t]) - t]
            upper = observed
            if A[ell] <= K[t]:
                upper = max(upper, w[ell] + 9 * (K[t] - A[ell]))
            gain_upper = min(9 * max(0, K[t] - K0), upper - mu0)
            if gain_upper <= thresholds[t]:
                if row['first_rank_drop'] is None:
                    raise AssertionError('false rank certificate')
                return dict(
                    prefix=ell,
                    A=A[ell],
                    t=t,
                    upper_gain=gain_upper,
                    strict_threshold=thresholds[t],
                    j0=row['J0'],
                    T=T,
                    actual_first=row['first_rank_drop'],
                    full_word=len(A) - 1,
                )
    if row['first_rank_drop'] is not None:
        raise AssertionError('complete actual rank drop missed by envelope')
    return None


def robust_certificate(m, mult=3, add=1):
    n, A, C, P = (m, 0, 0, 1)
    n1, a0 = step(m, mult, add)
    K1 = a0 + H(n1, 16)
    for t in range(1, K1 + 1):
        n, a = step(n, mult, add)
        C = mult * C + add * (1 << A)
        A += a
        P *= mult
        if A > K1:
            return None
        b = P * m + C
        if b**10 < m**10 << 19 * t and b**154 << 9 < m**154 << 19 * t + 135 * A:
            return dict(t=t, A=A, modulus=1 << A + 1, residue=m % (1 << A + 1))
    return None


survivors = [
    1723519,
    3732423,
    5649499,
    6649279,
    8400511,
    9973919,
    10507503,
    13298559,
    14960879,
    15761255,
]
out = {'prefix_envelopes': {}, 'source_truncation': {}, 'robust_families': {}}
for m in survivors + [16408062403, 10383226991]:
    out['prefix_envelopes'][str(m)] = envelope(m)
    k = m.bit_length() - 1
    small = m - (1 << k)
    n, q = (m, small)
    common = []
    for _ in range(2 * k + 3):
        nn, a = step(n)
        qq, b = step(q)
        if a != b:
            break
        common.append(a)
        n, q = (nn, qq)
    out['source_truncation'][str(m)] = dict(
        lower=small,
        common_letters=len(common),
        common_A=sum(common),
        large_drop=analyse(m)['first_rank_drop'],
        lower_drop=analyse(small)['first_rank_drop'],
        lower_R3=horizon_rule(small, orbit_word(small, 20 * k)),
        large_R3=horizon_rule(m, orbit_word(m, 20 * k)),
    )
for m in [3, 5, 7, 27, 31, 63, 127]:
    cert = robust_certificate(m)
    if cert is None:
        raise AssertionError('test family expected a robust prefix certificate')
    t, M = (cert['t'], cert['modulus'])
    tests = []
    for y in [0, 1, 2, 17, 2**20]:
        n = m + y * M
        row = analyse(n)
        actual = Word(actual_closure(n))
        direct = actual.failure(n)
        gain = direct[3][t] - direct[3][0]
        if actual.rank_nondrop(n, t, gain):
            raise AssertionError('parametric source transfer failed')
        tests.append(n)
    out['robust_families'][str(m)] = dict(certificate=cert, tested=tests)
out['control_envelopes'] = {}
for mult, add, m in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)]:
    out['control_envelopes'][f'{mult},{add},{m}'] = envelope(m, mult, add)
    if robust_certificate(m, mult, add) is not None:
        raise AssertionError('native minimum-rank cycle point passed robust guard')
data = json.loads(
    (
        ROOT
        / 'wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/assets/period_height_witness.json'
    ).read_text()
)
q = Fraction(int(data['source_numerator']), int(data['source_denominator']))
out['rational_witness_envelope'] = envelope(q)
pass
pass
