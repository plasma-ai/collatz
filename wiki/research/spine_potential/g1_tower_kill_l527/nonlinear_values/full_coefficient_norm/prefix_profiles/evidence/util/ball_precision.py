"""Exact uniform polynomial order on a dyadic residue class, no future data."""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

from . import profile_walk as w

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def order(poly, a, sigma):
    vals = [w.value(poly, a + 2**sigma * j) for j in range(len(poly))]
    nonzero = [x for x in vals if x]
    w.check(bool(nonzero), 'nonzero polynomial has a nonzero sample')
    k = min(w.c.v2(x) for x in nonzero)
    differences = vals[:]
    leading = []
    while differences:
        leading.append(differences[0])
        differences = [b - a for a, b in zip(differences, differences[1:])]
    w.check(
        math.gcd(*vals) == math.gcd(*leading),
        'values and Newton differences give same fixed divisor',
    )
    return k, vals


def main():
    trials = 0
    for degree in range(1, 5):
        for poly in itertools.product(range(-2, 3), repeat=degree + 1):
            if not poly[-1] or math.gcd(*poly) != 1:
                continue
            for sigma in [0, 1, 3]:
                a = 1 if sigma else 0
                k, vals = order(poly, a, sigma)
                w.check(
                    k <= degree * sigma + w.c.v2(math.factorial(degree)),
                    'primitive degree precision ceiling',
                )
                for t in [-9, -3, -1, degree + 1, degree + 5, 2**8 + 3]:
                    w.check(
                        w.value(poly, a + 2**sigma * t) % 2**k == 0,
                        'independent residue-class sample',
                    )
                trials += 1
    sharp = []
    for degree in range(1, 17):
        for sigma in [0, 1, 5]:
            a = 3
            poly = w.flint.fmpz_poly([1])
            for j in range(degree):
                poly *= w.flint.fmpz_poly([-a - 2**sigma * j, 1])
            pp = list(map(int, poly.coeffs()))
            k, _ = order(pp, a, sigma)
            target = degree * sigma + w.c.v2(math.factorial(degree))
            w.check(k == target, 'falling-factorial sharpness')
            sharp.append({'degree': degree, 'sigma': sigma, 'order': k})
    cached = json.loads((HERE / 'profile_walk.json').read_text())
    rows = []
    for walk in cached['walks']:
        f = w.c.word(4096, walk['name'])
        enhanced = 0
        for row in walk['rows']:
            _, sigma, a = w.source(f, row['M'])
            for s in row['profiles']:
                k, _ = order(s['primitive'], a, sigma)
                w.check(k >= s['order'], 'ball order includes previous certified order')
                if k > s['order']:
                    enhanced += 1
                    rows.append(
                        {
                            'name': walk['name'],
                            'M': row['M'],
                            'old': s['order'],
                            'new': k,
                            'sigma': sigma,
                            'primitive': s['primitive'],
                        }
                    )
        print(
            walk['name'],
            'profile occurrences with improved order',
            enhanced,
            flush=True,
        )
    out = {
        'small_polynomials': trials,
        'sharpness': sharp,
        'profile_improvements': rows,
        'checks': w.CHECKS,
    }
    (HERE / 'ball_precision.json').write_text(json.dumps(out, indent=1) + '\n')
    print('PASS', w.CHECKS, flush=True)


if __name__ == '__main__':
    main()
