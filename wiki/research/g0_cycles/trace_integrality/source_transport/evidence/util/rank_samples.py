"""Counterexample test of automatic rank decrease under Phi6 inverse.

Exhaust every binary power-coordinate target at odd K<=17 and sample
bounded multilevel targets at K<=61. Both source and target must decode
as positive words of the identical coprime positive-D cell. This is
changed-forcing calibration, not an ordinary-source census.
"""

from __future__ import annotations

import json
import random
from collections import Counter
from math import gcd
from pathlib import Path

from .common import carry, literal, need
from .cyclotomic import local_rule
from .dyadic import decode, mul, power_sparse

HERE = Path(__file__).resolve().parents[1] / 'output'


def mxcarry(e):
    K = len(e)
    D = 2 ** sum(e) - 3**K
    r = carry(e, 3)
    mx = r
    for v in e:
        need((3 * r + D) % (1 << v) == 0, 'exact carry rotation')
        r = (3 * r + D) >> v
        mx = max(mx, r)
    return mx


def inspect(g, stats, failures):
    K = len(g)
    Phi = (1, -1, 1) + (0,) * (K - 3)
    if not local_rule(g):
        return
    stats['local_admissions'] += 1
    f = mul(Phi, g)
    need(power_sparse(f), 'local characterization')
    for A in range((3**K).bit_length(), 2 * K):
        if gcd(K, A) > 1:
            continue
        v, e = decode(g, A), decode(f, A)
        if e is None or v is None:
            continue
        stats['word_pairs'] += 1
        ms, mt = mxcarry(e), mxcarry(v)
        stats['lower'] += mt < ms
        stats['equal'] += mt == ms
        stats['higher'] += mt > ms
        if 2 ** (A * (K - 1)) < 2 * 3 ** (K * (K - 1)):
            stats['near_cell_pairs'] += 1
            need(mt < ms, 'proved near-cell strict rank law')
        if mt >= ms and len(failures) < 10:
            D = 2**A - 3**K
            b = D // gcd(D, carry(e, 3))
            xs, ys = literal(e, 3, b), literal(v, 3, b)
            need(ys is not None, 'integrality still transfers')
            failures.append(
                dict(
                    e=e,
                    v=v,
                    g=g,
                    f=f,
                    A=A,
                    K=K,
                    b=b,
                    E=D // b,
                    source_max=max(xs),
                    target_max=max(ys),
                )
            )


def main():
    stats = Counter()
    failures = []
    for K in range(3, 18, 2):
        for mask in range(1 << K):
            g = tuple(1 + ((mask >> i) & 1) for i in range(K))
            stats['binary_vectors'] += 1
            inspect(g, stats, failures)
        print(K, dict(stats), flush=True)
    rng = random.Random(20261027)
    for K in (11, 13, 17, 19, 23, 29, 31, 41, 61):
        for _ in range(5000):
            h = []
            while len(h) < K:
                h.extend([rng.randrange(5)] * rng.randrange(2, 7))
            g = tuple(1 << x for x in h[:K])
            stats['multilevel_samples'] += 1
            inspect(g, stats, failures)
    (HERE / 'rank_samples.json').write_text(
        json.dumps(dict(stats=stats, failures=failures), indent=1) + '\n'
    )
    print('FINAL', dict(stats), 'FAILURES', failures, flush=True)


if __name__ == '__main__':
    main()
