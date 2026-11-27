"""Same-seed, all-content tests of lowering normalization by two levels.

Every source is a literal orbit. Global pd labels below are used only for a
completed Collatz orbit. Control maps are not asserted to solve the target.
"""

import math
from fractions import Fraction as F

from .common import need
from .return_data import data, normalize
from .return_pairs import normalized_pair, report
from .return_shadow import pd_indices


def lower(D, L, h=2):
    p, q = D['p'], D['q']
    out = {k: list(L[k]) for k in ('a', 'r', 'u', 'O')}
    digits = [None] * len(L['a'])
    for t, a in enumerate(L['a']):
        if a < h:
            continue
        out['a'][t] = a - h
        out['r'][t] = D['vals'][t] % p ** (a - h)
        out['u'][t] = D['vals'][t] // p ** (a - h)
        out['O'][t] = D['O'][t] - (a - h)
        d = (L['r'][t] - out['r'][t]) // p ** (a - h)
        digits[t] = d
        need(0 <= d < p**h, 'refined digit range')
        need(out['u'][t] == p**h * L['u'][t] + d, 'exact digit reconstruction')
        weight = F(D['P'][t] + abs(D['E'][t] - q**t * out['r'][t]), p ** (a - h) * q**t)
        need(weight <= p**h * L['w'][t] + d, 'charged full source weight')
    return out, digits


def shifted(D, L, starts, gamma, mu, s):
    counts = [L['O'][t + s] - L['O'][t] for t in starts]
    M = max(counts)
    lam = [D['p'] ** (M - c) for c in counts]
    pair = normalized_pair(
        D, L, [t + s for t in starts], [g * l for g, l in zip(gamma, lam)], mu
    )
    return pair, lam


def case(tag, seed, starts, gamma, mu, steps=12):
    D = data(tag, seed, max(starts) + steps + 10)
    L = normalize(D)
    low, d = lower(D, L)
    p, q = D['p'], D['q']
    need(
        all(L['a'][t + s] >= 2 for t in starts for s in range(steps)),
        'levels available',
    )
    rows = []
    for s in range(steps):
        fc, lam = shifted(D, L, starts, gamma, mu, s)
        fl, lamlow = shifted(D, low, starts, gamma, mu, s)
        need(lam == lamlow, 'unchanged aligned clock')
        correction = (
            sum(g * l * d[t + s] for g, l, t in zip(gamma, lam, starts))
            - (p * p - 1) * mu
        )
        T = max(starts) + s
        need(
            fl[0] == p * p * fc[0] and fl[1] == p * p * fc[1] + q**T * correction,
            'complete two-level polynomial correction',
        )
        need(fl[2] == p * p * fc[2] + correction, 'same-seed correction value')
        rec = report(*fl, D['vals'][0], T, q)
        if fl[2]:
            gcd = math.gcd(fl[0], fl[1])
            odd = gcd // (gcd & -gcd)
            j = abs(fl[2])
            kappa = j // ((j & -j) * odd)
            need(kappa >= 1 and kappa % 2 == 1, 'entire odd content counted')
            scaledA = F(fl[0], q**T)
            scaledB = F(fl[1], q**T)
            ratio = F(j) / (kappa * (abs(scaledA) + abs(scaledB)))
            need(
                ratio == F(2 ** rec['precision'], int(rec['height'])),
                'exact surplus identity',
            )
            rec['kappa'] = str(kappa)
            rec['exact_ratio'] = str(ratio)
        rows.append(dict(s=s, correction=str(correction), image=rec))
    return dict(map=tag, seed=str(seed), starts=starts, gamma=gamma, mu=mu, rows=rows)


def run():
    out = []
    out.append(case('collatz', 27, [37, 43, 46], [-257, 689, -432], 3, steps=10))
    D = data('collatz', 27, 300)
    need(D['vals'][-1] in (2, 3), 'completed Collatz control')
    need(
        all(t in pd_indices(D['vals']) for t in (37, 43, 46)),
        'original global pd starts',
    )
    for tag, seed, starts in [
        ('V', 1, [30, 40, 51]),
        ('quinary', 7, [30, 40, 51]),
        ('full_digit', 4, [8, 11, 15]),
    ]:
        out.append(case(tag, seed, starts, [2, -3, 1], 3))
    # Signed cycles need not have bounded levels. Their quotients eventually
    # vanish, and they do not satisfy the positive divergent phase premise.
    signed = []
    for seed in (5, 17):
        D = data('signed', seed, 120)
        L = normalize(D)
        signed.append(
            dict(
                seed=seed,
                max_level=max(L['a']),
                distinct_states=len(set(D['vals'])),
                terminal_quotients=L['u'][-8:],
            )
        )
    result = dict(cases=out, signed_cycle_scope=signed)
    return result
