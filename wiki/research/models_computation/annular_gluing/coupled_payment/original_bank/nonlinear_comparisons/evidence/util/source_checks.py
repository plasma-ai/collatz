"""Exact source inequalities, Newton and digit witnesses, and native controls."""

import json
from math import isqrt
from pathlib import Path
from fractions import Fraction as F
from .native import step, newton, orbit, finite_diff_bound

ROOT = Path(__file__).resolve().parents[1] / 'assets'


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def feature(y, w):
    ds = []
    while y:
        ds.append(y % 8)
        y //= 8
    size = 8**w
    vec = [0] * (size + 9)
    padded = [0] * (w - 1) + ds + [0] * (w - 1)
    for i in range(len(padded) - w + 1):
        vec[sum(padded[i + j] * 8**j for j in range(w))] += 1
    vec[size + int(ds[0] == 7)] += 1
    vec[size + 2 + ds[-1] - 1] += 1
    return vec


def windows():
    rows = json.loads((ROOT / 'window_energy.json').read_text())
    need([row['width'] for row in rows] == [1, 2, 3], 'all three claimed window widths')
    total = 0
    for row in rows:
        w = row['width']
        need(len(row['atoms']) == {1: 9, 2: 35, 3: 267}[w], 'retained dual coverage')
        n = 8**w
        sums = [F(0)] * (n + 9)
        mass = F(0)
        for atom in row['atoms']:
            y, z = atom['y'], atom['z']
            weight = F(atom['weight'])
            need(y > 0 and y % 8 in (0, 7) and z % 8 in (0, 7), 'positive legal atom')
            need(step(y) == z and weight > 0, 'exact successor and positive multiplier')
            a, b = feature(y, w), feature(z, w)
            sums = [s + weight * (x - v) for s, x, v in zip(sums, a, b)]
            mass += weight
            total += 1
        need(mass == 1, 'normalized dual')
        need(
            all(s <= 0 for s in sums[:n]) and all(s == 0 for s in sums[n:]),
            'dual signs',
        )
        need(
            {str(k): str(v) for k, v in enumerate(sums) if v} == row['totals'],
            'reconstructed totals',
        )
    print('exact window dual atoms', total)


def newton_test():
    y = 198535
    ds = newton(orbit(y))
    need(ds[6] == -1 and y + 1 < 8**6, 'integer Newton counterexample')
    # For every real binary continuation, xi in [y,y+1] gives
    # Delta^6 r=xi/8^6+1>1 despite xi/8^6<1.
    for row in finite_diff_bound(30):
        k = row['k']
        exact = (F(2 ** (k - 1)) + F(8, 9**k)) / 17
        need(F(row['max_abs']) == exact, 'sharp binomial tail formula')
    need(F(1000360, 531441) > 1, 'sixth-order tail exceeds one')
    print('Newton counterexample and 30 exact sharp-tail values')


def nonlinear():
    cases = json.loads((ROOT / 'nonlinear_comparisons.json').read_text())
    count = guards = prime_guards = aligned = 0
    for case in cases:
        P, Q, N, d, y, w = [case[k] for k in ('P', 'Q', 'N', 'd', 'y', 'word')]
        R = P - Q
        state = y
        for e in w:
            need((state + e) % Q == 0, 'one positive original')
            state = (P * state + R * e) // Q
        if (P, Q) == (243, 128):
            need(y % 115 == 106, '243/128 native coset')
        if (P, Q) == (2187, 2048):
            need(y % 139 == 0, '2187/2048 native coset')
        powers = [
            [1] + [0] * (N - 1),
            w,
            [sum(w[j] * w[i - j] for j in range(i + 1)) for i in range(N)],
        ]
        for row in case['rows']:
            A = row['polynomial_in_XZ']
            for i in range(N):
                need(
                    sum(
                        a * powers[j][i - l]
                        for j, part in enumerate(A)
                        for l, a in enumerate(part)
                        if i >= l
                    )
                    == 0,
                    'formal comparison',
                )
            U = [sum(a * Q**l * P ** (d - l) for l, a in enumerate(part)) for part in A]
            cs = [R ** (2 - j) * (-P) ** j * U[j] for j in range(3)]
            T = sum(
                R ** (2 - j)
                * P**j
                * sum(abs(a) * Q**l * P ** (d - l) for l, a in enumerate(part))
                for j, part in enumerate(A)
            )
            need(
                cs == row['coefficients'] and T == row['cost'],
                'cleared dividend and cost',
            )
            D = sum(c * y**j for j, c in enumerate(cs))
            need(
                D % Q**N == 0 and abs(D) < (y + 1) ** 2 * T,
                'divisibility and full cost',
            )
            c, b, a = cs
            if a:
                disc = b * b - 4 * a * c
                sq = isqrt(disc) if disc >= 0 else None
                candidates = (
                    []
                    if sq is None or sq * sq != disc
                    else [F(-b + sq, 2 * a), F(-b - sq, 2 * a)]
                )
            elif b:
                candidates = [F(-c, b)]
            else:
                need(c != 0, 'nonzero evaluated polynomial')
                candidates = []
            positive = sorted(
                {int(q) for q in candidates if q.denominator == 1 and q > 0}
            )
            need(
                positive == row['positive_integer_roots'],
                'complete positive integer root check',
            )
            need(row['guarded'] == (not positive), 'arithmetic guard classification')
            if row['guarded']:
                need(
                    D != 0 and (y + 1) ** 2 * T > Q**N,
                    'guard pays only its source bound',
                )
                guards += 1
            for ell in row['prime_guards']:
                need(
                    all(
                        sum(c * a**j for j, c in enumerate(cs)) % ell
                        for a in range(ell)
                    ),
                    'prime obstruction has no root',
                )
            prime_guards += bool(row['prime_guards'])
            if (P, Q) == (3, 2) and (y + 1) ** 2 * T < Q**N:
                need(D == 0 and y in row['positive_integer_roots'], 'control alignment')
                aligned += 1
            if case['name'].startswith('alternating'):
                need(
                    sum(c * F(-8, 17) ** j for j, c in enumerate(cs)) == 0,
                    'bounded rational periodic member survives',
                )
            count += 1
        thresholds = {
            'random_84': 68,
            'other_native_243_48': 86,
            'other_native_2187_48': 150,
        }
        if case['name'] in thresholds:
            e = thresholds[case['name']]
            need(
                any(
                    row['guarded'] and Q**N > 2 ** (2 * e) * row['cost']
                    for row in case['rows']
                ),
                'reported exact source-price floor',
            )
    need(
        (count, guards, prime_guards, aligned) == (428, 319, 167, 109),
        'complete retained row and guard coverage',
    )
    print(
        'nonlinear rows',
        count,
        'guarded',
        guards,
        'prime guarded',
        prime_guards,
        'affordable aligned control rows',
        aligned,
    )


def cycles():
    specs = [
        (3, -1, 5, 2, 4),
        (3, -1, 17, 7, 2224),
        (5, 1, 13, 3, -36),
        (5, 1, 17, 3, -48),
    ]
    out = []
    for a, b, m, period, Dlap in specs:
        n = m
        A = C = 0
        for t in range(period):
            z = a * n + b
            v = (z & -z).bit_length() - 1
            C = a * C + b * 2**A
            A += v
            n = z >> v
        need(n == m and 2**A - C - a**period == Dlap, 'native control lap')
        K = 3 * (m + 5) + 12 * (m + 5).bit_length() + 36
        n = m
        x = F(1)
        first = None
        for t in range(250):
            if F(t + 8 * (n.bit_length() - 1)) + x * (n + 1) > K:
                first = t
                break
            z = a * n + b
            v = (z & -z).bit_length() - 1
            x *= F(2**v, a)
            n = z >> v
        need(first is not None, 'fixed bank must exhaust on a cycle')
        out.append((a, b, m, period, Dlap, first))
    need([x[-1] for x in out] == [98, 111, 80, 88], 'retained control times')
    print('fixed-original native cycle tests', out)
