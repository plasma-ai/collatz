"""Priced degree release and primitive odd-content cancellation, prefix only."""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path

from . import profile_walk as w

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def saturation(rows, data):
    pool = []
    for s in [*w.choose(rows), *sorted(rows, key=lambda s: Q(s['gain']), reverse=True)]:
        if s is not None and s not in pool:
            pool.append(s)
        if len(pool) >= 6:
            break
    out = []
    tested = 0
    for size in [2, 3]:
        for ids in itertools.combinations(range(len(pool)), size):
            ss = [pool[i] for i in ids]
            K = max(s['order'] for s in ss)
            ts = [2 ** (K - s['order']) for s in ss]
            for rest in itertools.product([-1, 1], repeat=size - 1):
                cc = [1, *rest]
                tested += 1
                H = [
                    sum(v * t * s['primitive'][j] for v, t, s in zip(cc, ts, ss))
                    for j in range(data['D'] + 1)
                ]
                if not any(H):
                    continue
                content = math.gcd(*H)
                if content % 3:
                    continue
                vector = [
                    sum(
                        Q(v * t * s['lift'][j], s['content'])
                        for v, t, s in zip(cc, ts, ss)
                    )
                    for j in range(data['D'] * (data['L'] + 1))
                ]
                result = w.describe(vector, data, 'odd_content')
                w.check(result is not None, 'nonzero saturated image')
                w.check(
                    result['primitive'] == [x // content for x in H],
                    'full primitive cancellation',
                )
                odd = content // 2 ** w.c.v2(content)
                lower = Q(odd) / sum(1 / Q(s['gain']) for s in ss)
                w.check(
                    Q(result['gain']) >= lower, 'odd content paid harmonic lower bound'
                )
                w.check(
                    result['order'] >= max(0, K - w.c.v2(content)),
                    'aligned order survives primitive content',
                )
                out.append(
                    {
                        'indices': ids,
                        'coefficients': cc,
                        'aligned_order': K,
                        'aligned_content': str(content),
                        'odd_content': str(odd),
                        'bound': str(lower),
                        'result': result,
                    }
                )
    return {'pool': pool, 'combinations_tested': tested, 'candidates': out}


def profile(rows):
    return [None if s is None else s['gain'] for s in w.choose(rows)]


def trial(name, f, L, M, D, B, p=3, e=1, bank=None):
    data = w.setup(f, L, M, D, B, p, e)
    rows = w.fresh(data)
    sat = saturation(rows, data)
    newrows = [x['result'] for x in sat['candidates']]
    allrows = [*rows, *newrows]
    if bank is not None:
        for s in allrows:
            val = w.value(s['primitive'], bank)
            w.check(val % 2 ** s['order'] == 0, 'released control order')
            if s['guards'][bank % 3]:
                w.check(val and Q(s['gain']) <= 1, 'released actual-residue ceiling')
    out = {
        'name': name,
        'L': L,
        'M': M,
        'D': D,
        'trial_bank': B,
        'source_precision': data['precision'],
        'p': p,
        'e': e,
        'bank': bank,
        'fresh': rows,
        'saturation': sat,
        'profile_before': profile(rows),
        'profile_after': profile(allrows),
    }
    pretty = lambda pp: [None if x is None else round(w.lg(x), 3) for x in pp]
    print(
        name,
        L,
        M,
        D,
        'fresh',
        pretty(out['profile_before']),
        'sat',
        pretty(out['profile_after']),
        'candidates',
        len(newrows),
        flush=True,
    )
    return out


def main():
    out = {'trials': []}
    for name, points in [('tm', [33, 42, 78]), ('shallow', [43, 45, 48, 63, 72])]:
        f = w.c.word(4096, name)
        for M in points:
            L = (M + 5) // 3
            for dL, D in [(0, 3), (1, 3), (2, 3), (0, 4), (0, 5)]:
                out['trials'].append(trial(name, f, L + dL, M, D, 1024))
            (HERE / 'degree_release.json').write_text(json.dumps(out, indent=1) + '\n')
    f, _ = w.a.critical_word(1024)
    for M in [27, 60, 90]:
        for D in [1, 3, 4, 5]:
            out['trials'].append(trial('critical', f, (M + 5) // 3, M, D, 1024))
    for p, e, x0 in [(3, 1, 6), (3, 1, 27), (3, -1, 17), (5, 1, 7)]:
        bank = (p - 2) * x0 + e
        f = w.n.orbit_f(x0, p, e, 4096)
        for D in [3, 4, 5]:
            out['trials'].append(trial('control', f, 10, 27, D, bank, p, e, bank))
    out['checks'] = w.CHECKS
    (HERE / 'degree_release.json').write_text(json.dumps(out, indent=1) + '\n')
    print('PASS', w.CHECKS, flush=True)


if __name__ == '__main__':
    main()
