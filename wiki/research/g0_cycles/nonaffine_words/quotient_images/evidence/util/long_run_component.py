"""Exact tests of the unbounded four-state ordinary component constructor."""

from __future__ import annotations

import itertools
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from util.changed import cycle, gauge, need
from util.quotient import oddstep

OUT = Path(__file__).resolve().parents[1] / 'output'
STATES = (
    (F(28, 9), F(1, 9)),
    (F(7, 9), F(-2, 9)),
    (F(7, 18), F(-1, 18)),
    (F(7, 36), F(1, 36)),
)
EDGES = ((0, 1, 3, 1), (1, 1, 1, 1), (1, 2, 3, 2), (2, 3, 4, 3), (3, 7, 3, 0))


def words(rs):
    return (
        sum(((1,) * r + (2, 3, 7) for r in rs), ()),
        sum(((3,) + (1,) * (r - 1) + (3, 4, 3) for r in rs), ()),
        sum(((0,) + (1,) * r + (2, 3) for r in rs), ()),
    )


def verify(rs, d=1):
    w, v, st = words(rs)
    xs, ys = cycle(w, 3, d), cycle(v, 3, d)
    if min(xs) < 3 * d or d <= 0:
        return None
    need(
        all(STATES[s][0] * x + d * STATES[s][1] == y for s, x, y in zip(st, xs, ys)),
        'all state values from one source',
    )
    need(
        all(
            oddstep(ys[i], 3, d) == (ys[(i + 1) % len(ys)], v[i])
            for i in range(len(ys))
        ),
        'literal whole target',
    )
    need(max(ys) < max(xs), 'strict original maximum')
    need(max(ys) <= max(xs) - F(8 * d, 9), 'uniform rational gap')
    need(
        len(set(ys)) <= len(set(xs)), 'primitive period comparison on primitive samples'
    )
    pp, qq = gauge(w, xs)
    aa = (2, 0, -1, -2)
    shift = max(0, max(aa[s] - (p.bit_length() - 1) for s, p in zip(st, pp)))
    p0 = 7 * 2**shift
    b = xs[0].denominator
    p = p0 if p0 % 2 else p0 + 9 * b
    radius = 0
    residues = []
    lifts = []
    for i, (s, P, Q, Y) in enumerate(zip(st, pp, qq, ys)):
        lift = 2 ** (shift + P.bit_length() - 1 - aa[s])
        residue = p * Q - 9 * lift * Y
        need(residue.denominator == 1, 'integer residue')
        zz = p * Q
        r0 = zz.numerator * pow(zz.denominator, -1, 9) % 9
        if 2 * r0 >= 9:
            r0 -= 9
        z = (residue - r0) / 9
        need(z.denominator == 1, 'full residue congruence')
        radius = max(radius, int(abs(z)))
        need((9 * lift * Y + residue) / (p * P) == xs[i], 'exact inverse')
        need(Y.denominator == b // gcd(b, p), 'whole reduced target conductor')
        residues.append(residue)
        lifts.append(lift)
    if all(x.denominator == 1 for x in xs):
        need(all(y.denominator == 1 for y in ys), 'whole ordinary target')
        need(max(ys) <= max(xs) - 2, 'integer maximum gap')
    return dict(
        blocks=rs,
        forcing=d,
        source=w,
        target=v,
        source_values=xs,
        target_values=ys,
        p=p,
        q=9,
        radius=radius,
        source_p=pp,
        source_q=qq,
        target_lifts=lifts,
        residues=residues,
        source_primitive=len(set(xs)),
        target_primitive=len(set(ys)),
    )


def main():
    OUT.mkdir(exist_ok=True)
    for i, e, f, j in EDGES:
        a, b = STATES[i]
        ap, bp = STATES[j]
        need(3 * a / 2**f == ap * 3 / 2**e, 'all-x slope identity')
        need((3 * b + 1) / 2**f == ap / 2**e + bp, 'all-x unit forcing identity')
    tested = 0
    for n in (1, 2, 3):
        for rs in itertools.product(range(3, 17), repeat=n):
            w, v, st = words(rs)
            D = 2 ** sum(w) - 3 ** len(w)
            if D <= 0:
                continue
            xs = cycle(w)
            if min(xs) < 3 or len(set(xs)) != len(w):
                continue
            row = verify(rs)
            need(row is not None, 'guarded source verified')
            tested += 1
    need(tested == 138, 'complete declared primitive sample domain')
    rational = verify((12,))
    integral = verify((12,), 2428309)
    saved = json.loads((OUT.parent / 'assets/four_state_rows.json').read_text())
    actual = json.loads(json.dumps([rational, integral], default=str))
    need(saved == actual, 'retained exact source, target, residue and inverse inputs')
    need(
        rational['p'] == 7 and rational['radius'] == 14,
        'prime control exact parameters',
    )
    need(
        max(rational['target_values']) == F(1701371537, 2428309), 'prime target maximum'
    )
    # A false forcing change fails at the first edge in each native control.
    for m, d, x in ((5, 1, 13), (5, 1, 17), (3, -1, 5), (3, -1, 17)):
        A, B = STATES[0], STATES[1]
        defect = (m * (A[0] * x + A[1]) + d) / 8 - (B[0] * (m * x + d) / 2 + B[1])
        need(defect != 0, 'native nonunit-map identity rejected')
        need(
            defect == (F(1, 36) if m == 5 else F(19, 36)), 'exact native control defect'
        )
        print('CONTROL_DEFECT', m, d, x, defect, flush=True)
    # Exact whole source word for r=13 has negative unit fixed points.
    need(max(cycle(words((13,))[0])) < 0, 'negative unit word fails positivity')
    print(
        'AFFINE_EDGES',
        len(EDGES),
        'GUARDED_PRIMITIVE_SAMPLES',
        tested,
        'PRIME_COUNTS',
        len(rational['source']),
        sum(rational['source']),
        flush=True,
    )
    (OUT / 'long_run_component.json').write_text(
        json.dumps(
            dict(tested=tested, rational=rational, integral=integral),
            default=str,
            indent=2,
        )
        + '\n'
    )


if __name__ == '__main__':
    main()
