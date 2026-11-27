"""Exact finite tests of forced continuation and signed carry identities."""

from pathlib import Path
from fractions import Fraction as Q
import json, math
from .shared import OUT


def v2(n):
    if not n:
        raise AssertionError('Exact obligation failed: n')
    return (abs(n) & -abs(n)).bit_length() - 1


def step(x, p=3, e=1):
    return (p * x + e) // 2 if x & 1 else x // 2


def orbit_to_cycle(x0, limit=100000):
    x = x0
    seen = {}
    xs = []
    while x not in seen and len(xs) < limit:
        seen[x] = len(xs)
        xs.append(x)
        x = step(x)
    return (xs, seen.get(x))


def pd_indices(xs, start):
    if not start is not None:
        raise AssertionError('Exact obligation failed: start is not None')
    cyc = xs[start:]
    ext = xs + cyc * 2
    scores = [3 * v2(x + 1) - 2 * t for t, x in enumerate(ext)]
    best = -(10**100)
    inds = []
    for t in range(len(ext) - 1, -1, -1):
        if scores[t] >= best and t < len(xs):
            inds.append(t)
        best = max(best, scores[t])
    return sorted(inds)


def probe():
    rows = []
    for d in range(1, 41):
        for m in [1, 3, 5, 7, 15, 31, 63]:
            x0 = 2**d * m - 1
            xs, start = orbit_to_cycle(x0)
            if start is None:
                rows.append({'d': d, 'm': m, 'censored': True, 'steps': len(xs)})
                continue
            inds = pd_indices(xs, start)
            if m == 1:
                if not 0 in inds:
                    raise AssertionError('Exact obligation failed: 0 in inds')
            bad = [
                (t, v2(x + 1))
                for t, x in enumerate(xs)
                if 3 * v2(x + 1) > 3 * d + 2 * t
            ]
            if not (0 in inds) == (not bad):
                raise AssertionError(
                    'Exact obligation failed: (0 in inds) == (not bad)'
                )
            rows.append(
                {
                    'd': d,
                    'm': m,
                    'initial_pd': 0 in inds,
                    'steps': len(xs),
                    'first_later_pd': next((t for t in inds if t > 0), None),
                    'first_later_pd_depth': next(
                        (v2(xs[t] + 1) for t in inds if t > 0), None
                    ),
                    'first_violation': bad[0] if bad else None,
                    'cycle_entry': start,
                }
            )
    controls = []
    for p, e, x0 in [
        (3, 1, 1),
        (3, 1, 6),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, -1, 1),
    ]:
        x = x0
        N = (p - 2) * x0 + e
        E = prev = 0
        j = 0
        c = 0
        fvals = []
        for t in range(160):
            if x & 1:
                f = 2**E - 2**prev
                prev = E
                c = p * c + 2**j * f if j else f
                F = Q(c, p**j)
                Z = p**j * N + e * c
                if not Z == 2**t * ((p - 2) * x + e):
                    raise AssertionError(
                        'Exact obligation failed: Z == 2 ** t * ((p - 2) * x + e)'
                    )
                primitive = math.gcd(p**j, c)
                raw = Q(2 ** v2(Z) * (primitive >> v2(primitive)), p**j + abs(c))
                root = Q(-e * c, p**j)
                allowed = not (root.denominator == 1 and root > 0)
                if allowed:
                    if not raw <= max(N, 1):
                        raise AssertionError(
                            'Exact obligation failed: raw <= max(N, 1)'
                        )
                if p == 3 and e == 1:
                    mant = x + 1 >> v2(x + 1)
                    if not raw / primitive == Q(N + F, 1 + F) / mant:
                        raise AssertionError(
                            'Exact obligation failed: raw / primitive == Q(N + F, 1 + F) / mant'
                        )
                j += 1
            else:
                E += 1
            x = step(x, p, e)
        controls.append({'p': p, 'e': e, 'x0': x0, 'N': N, 'checked_odd_times': j})
    if not Q(9 * (7 - 7), 4096) == 0:
        raise AssertionError('Exact obligation failed: Q(9 * (7 - 7), 4096) == 0')
    out = {
        'horizon_rows': rows,
        'signed_controls': controls,
        'horizon_summary': {
            'cases': len(rows),
            'censored': sum((r.get('censored', False) for r in rows)),
            'm1_pd': sum((r.get('initial_pd', False) for r in rows if r['m'] == 1)),
            'initial_pd': sum((r.get('initial_pd', False) for r in rows)),
        },
    }
    (OUT / 'attack_horizon.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: v for k, v in out.items() if k != 'horizon_rows'}, indent=2))
    print(
        'selected horizon rows',
        [r for r in rows if r['m'] == 1 and r['d'] in [2, 10, 20, 30, 40]],
    )
