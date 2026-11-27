"""Exact all-length repair tests, with no floating point or external premise.

The row lists are literal inputs. Calling them complete support graphs is a
separate conditional claim; no completeness assertion is needed here.
"""

from .guards import need
from collections import Counter
from fractions import Fraction
from math import gcd, lcm, prod
from pathlib import Path
import json
import time

ROOT = Path(__file__).resolve().parents[1] / 'output'
PRIMES = [5, 7, 11, 13, 17]
P7_ROWS = [
    (5, 4, 1),
    (7, 1, 11),
    (11, 1, 17),
    (13, 3, 5),
    (17, 2, 13),
    (65, 2, 49),
    (85, 8, 1),
    (121, 2, 91),
    (385, 2, 289),
    (833, 2, 625),
]


def factor(n):
    out, p = ({}, 2)
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def valuations(n, ps):
    out = []
    for p in ps:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        out.append(e)
    need(n == 1, 'exact obligation at source line 41')
    return out


def normalize(word, m=3, c=1):
    A, C = (0, 0)
    for a in word:
        need(a >= 1, 'exact obligation at source line 48')
        C = m * C + 2**A
        A += a
    D = 2**A - m ** len(word)
    need(D * c > 0, 'exact obligation at source line 52')
    x, states = (Fraction(c * C, D), [])
    for a in word:
        states.append(x)
        x = (m * x + c) / 2**a
    need(x == states[0], 'exact obligation at source line 57')
    need(all((x > 0 for x in states)), 'exact obligation at source line 58')
    return (D, states)


def raw_loop(rows, ps):
    need(
        all((3 * u + 1 == 2**a * v and gcd(u, v) == 1 for u, a, v in rows)),
        'exact obligation at source line 63',
    )
    need(
        prod((u for u, _, _ in rows)) == prod((v for _, _, v in rows)),
        'exact obligation at source line 64',
    )
    x, qs = (Fraction(1), [])
    for u, _, v in rows:
        qs.append(x)
        x *= Fraction(v, u)
    need(x == 1, 'exact obligation at source line 69')
    scale = lcm(*(x.denominator for x in qs))
    ns = [int(scale * x) for x in qs]
    common = gcd(*ns)
    ns = [n // common for n in ns]
    gs = [gcd(n, ns[(i + 1) % len(ns)]) for i, n in enumerate(ns)]
    need(
        gcd(*ns) == 1 and all((n % 2 == 1 for n in ns)),
        'exact obligation at source line 75',
    )
    for i, (u, a, v) in enumerate(rows):
        need(
            (ns[i] // gs[i], ns[(i + 1) % len(ns)] // gs[i]) == (u, v),
            'exact obligation at source line 77',
        )
        need(
            3 * ns[i] + gs[i] == 2**a * ns[(i + 1) % len(ns)],
            'exact obligation at source line 78',
        )
    word = [a for _, a, _ in rows]
    D, xs = normalize(word)
    state_valuations = [valuations(n, ps) for n in ns]
    actual_support = [
        p for j, p in enumerate(ps) if any((row[j] for row in state_valuations))
    ]
    need(len({x.denominator for x in xs}) == 1, 'exact obligation at source line 83')
    return dict(
        rows=rows,
        states=ns,
        gcds=gs,
        simple=len(set(ns)) == len(ns),
        allowed_primes=ps,
        support=actual_support,
        state_valuations=state_valuations,
        word=word,
        conductor=D,
        conductor_factors=factor(D),
        normalized=list(map(str, xs)),
        normalized_numerator_factors=[factor(x.numerator) for x in xs],
        denominator=xs[0].denominator,
        strict_descent=all((x < n for x, n in zip(xs, ns))),
    )


def certify_first_descent(M):
    """Induction on odd n: exact first descent proves convergence through M."""
    total_steps, largest_value, largest_start, longest, longest_start = (0, 1, 1, 0, 1)
    for n in range(3, M + 1, 2):
        x, steps = (n, 0)
        while x >= n:
            y = 3 * x + 1
            x = y // (y & -y)
            steps += 1
            need(steps < 100000, (n, x))
            if x > largest_value:
                largest_value, largest_start = (x, n)
        need(0 < x < n and x % 2 == 1, 'exact obligation at source line 104')
        if steps > longest:
            longest, longest_start = (steps, n)
        total_steps += steps
    return dict(
        maximum_start=M,
        odd_starts=(M + 1) // 2,
        total_shortcut_steps=total_steps,
        largest_odd_iterate=largest_value,
        its_start=largest_start,
        longest_first_descent=longest,
        its_start_for_length=longest_start,
    )


def small_paths():
    paths = {}
    for n in range(1, 16, 2):
        path, x = ([n], n)
        while x != 1:
            y = 3 * x + 1
            x = y // (y & -y)
            need(x not in path, 'exact obligation at source line 121')
            path.append(x)
        paths[n] = path
    return paths


def run():
    start = time.monotonic()
    out = {}
    weights = [-29, -35, -43, -46, -51]
    slacks = [2, 0, 0, 1, 0, 0, 3, 0, 0, 0]
    vectors = []
    for (u, a, v), slack in zip(P7_ROWS, slacks):
        need(3 * u + 1 == 2**a * v, 'exact obligation at source line 136')
        fu, fv = (valuations(u, PRIMES), valuations(v, PRIMES))
        d = [y - x for x, y in zip(fu, fv)]
        need(
            13 * a - 21 == sum((w * z for w, z in zip(weights, d))) + slack,
            'exact obligation at source line 139',
        )
        vectors.append(d)
    need(52**13 < 2**21 * 17**13, 'exact obligation at source line 141')
    sharp_counts = [0, 3, 2, 0, 3, 3, 0, 0, 1, 1]
    need(
        all(
            (
                sum((c * d[j] for c, d in zip(sharp_counts, vectors))) == 0
                for j in range(len(PRIMES))
            )
        ),
        'exact obligation at source line 145',
    )
    sharp_rows = [r for c, r in zip(sharp_counts, P7_ROWS) for _ in range(c)]
    need(
        len(sharp_rows) == 13 and sum((r[1] for r in sharp_rows)) == 21,
        'exact obligation at source line 148',
    )
    sharp = raw_loop(sharp_rows, PRIMES)
    param_coeffs = [
        [0, 1, 0, 0, 0],
        [2, 4, 10, 3, 1],
        [2, 4, 10, 2, -1],
        [1, 0, 0, 0, 0],
        [2, 3, 7, 3, -1],
        [1, 3, 7, 3, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 0, 1],
        [0, 0, 0, 1, 0],
        [0, 1, 2, 1, 0],
    ]
    for z in range(5):
        need(
            all(
                (
                    sum((param_coeffs[i][z] * vectors[i][j] for i in range(10))) == 0
                    for j in range(5)
                )
            ),
            'exact obligation at source line 159',
        )
    length_coeffs = [sum((row[z] for row in param_coeffs)) for z in range(5)]
    exponent_coeffs = [
        sum((row[z] * r[1] for row, r in zip(param_coeffs, P7_ROWS))) for z in range(5)
    ]
    need(length_coeffs == [8, 16, 37, 13, 0], 'exact obligation at source line 164')
    need(exponent_coeffs == [13, 26, 60, 21, 0], 'exact obligation at source line 165')
    out['P7_cone'] = dict(
        primes=PRIMES,
        rows=P7_ROWS,
        vectors=vectors,
        weights=weights,
        slacks=slacks,
        param_coeffs=param_coeffs,
        k_coeffs=length_coeffs,
        A_coeffs=exponent_coeffs,
        sharp_counts=sharp_counts,
        sharp_loop=sharp,
        paths=small_paths(),
    )
    merged_rows = [
        (7, 1, 11),
        (143, 1, 215),
        (215, 1, 323),
        (323, 1, 485),
        (7, 1, 11),
        (215, 1, 323),
        (121, 2, 91),
        (485, 4, 91),
        (323, 1, 485),
        (1261, 3, 473),
    ]
    merged = raw_loop(merged_rows, [5, 7, 11, 13, 17, 19, 43, 97, 137])
    need(
        merged['simple'] and merged['denominator'] == 499,
        'exact obligation at source line 180',
    )
    need(merged['conductor'] == 13 * 499, 'exact obligation at source line 181')
    need(merged['strict_descent'], 'exact obligation at source line 182')
    out['changed_family'] = merged
    b = json.loads((ROOT / 'balanced.json').read_text())
    bounds = {
        name: max((r[0] for r in d['rows']))
        for name, d in b.items()
        if d['m'] == 3 and d['c'] == 1
    }
    out['minimum_anchor'] = dict(
        bounds=bounds, certificate=certify_first_descent(max(bounds.values()))
    )
    controls = [
        ('M5', (1, 2), 3, -1, [5, 7]),
        ('M17', (1, 1, 1, 2, 1, 1, 4), 3, -1, [17, 25, 37, 55, 41, 61, 91]),
        ('F13', (1, 1, 5), 5, 1, [13, 33, 83]),
        ('F17', (1, 3, 3), 5, 1, [17, 43, 27]),
        ('R47_offset', (1, 1, 1, 4), 3, 47, [65, 121, 205, 331]),
    ]
    out['controls'] = {}
    for name, w, m, c, expected in controls:
        D, ns = normalize(w, m, c)
        need(ns == expected, 'exact obligation at source line 202')
        need(
            all(
                (
                    m * ns[i] + c == 2 ** w[i] * ns[(i + 1) % len(w)]
                    for i in range(len(w))
                )
            ),
            'exact obligation at source line 203',
        )
        out['controls'][name] = dict(
            word=w,
            m=m,
            c=c,
            states=expected,
            factors=[factor(n) for n in expected],
            conductor=D,
        )
    _, rational = normalize((1, 1, 1, 4))
    need(
        rational == [Fraction(n, 47) for n in [65, 121, 205, 331]],
        'exact obligation at source line 207',
    )
    out['controls']['R47_unit'] = dict(states=list(map(str, rational)), denominator=47)
    out['elapsed'] = time.monotonic() - start
    (ROOT / 'cone.json').write_text(json.dumps(out, indent=2) + '\n')
    for name in ('P7_cone', 'changed_family', 'minimum_anchor', 'controls'):
        print(name, json.dumps(out[name]), flush=True)
    print('elapsed', out['elapsed'])


if __name__ == '__main__':
    run()
