"""First tests of a period-tripling repair with isolated expanding blocks.

The source is P Q**r, P=11113 and Q=11114.  Its initial phase is the
minimum whenever D>0.  For each tested affine map we follow its exact
rational image, allowing a target period up to six source periods.
A non-return is only a bounded first-test failure, not nonexistence.
"""

from storage import output_path
from fractions import Fraction as F
from pathlib import Path
import json
import sys
from finite_cover import carry, det, valuation2


def follow(x, steps):
    if x <= 0 or x.numerator % 2 == 0 or x.denominator % 6 in (0, 2, 3, 4):
        return dict(status='not_positive_odd_prime_to_six', x=str(x))
    yn, yd = (x.numerator, x.denominator)
    start = yn
    seen = {yn}
    word = []
    for _ in range(steps):
        yn = 3 * yn + yd
        e = valuation2(yn)
        yn //= 2**e
        word.append(e)
        if yn == start:
            return dict(status='returned', n=len(word), A=sum(word), word=word)
        if yn in seen:
            return dict(status='preperiodic', steps=len(word))
        seen.add(yn)
    return dict(
        status='no_return_in_bound',
        steps=steps,
        prefix=word[:24],
        final_numerator_bits=yn.bit_length(),
    )


def run():
    P = (1, 1, 1, 1, 3)
    Q = (1, 1, 1, 1, 4)
    if not det(P + Q * 12) < 0 < det(P + Q * 13):
        raise RuntimeError('Requirement failed: det(P + Q * 12) < 0 < det(P + Q * 13)')
    maps = [
        (F(1, 16), F(145, 16)),
        (F(11, 18), F(-13, 18)),
        (F(73, 216), F(-161, 216)),
        (F(121, 384), F(7, 384)),
    ]
    rows = []
    for r in range(13, 101):
        u = P + Q * r
        c, d = (carry(u), det(u))
        if not d > 0:
            raise RuntimeError('Requirement failed: d > 0')
        q = F(c, d)
        if not q > F(211, 13):
            raise RuntimeError('Requirement failed: q > F(211, 13)')
        targets = []
        for lam, mu in maps:
            y = lam * q + mu
            row = follow(y, 6 * len(u))
            row['H'] = [str(lam), str(mu)]
            row['image_below_source'] = 0 < y < q
            if row['status'] == 'returned':
                row['same_clock_ratio'] = F(row['A'], row['n']) == F(sum(u), len(u))
            targets.append(row)
        rows.append(
            dict(
                r=r,
                minimum=str(q),
                minimum_at_least_17=q >= 17,
                ordinary_integer=q.denominator == 1,
                targets=targets,
            )
        )
    threshold = next((row['r'] for row in rows if not row['minimum_at_least_17']))
    if not threshold == 61:
        raise RuntimeError('Requirement failed: threshold == 61')
    if not all(
        (
            F(rows[j + 1]['minimum']) < F(rows[j]['minimum'])
            for j in range(len(rows) - 1)
        )
    ):
        raise RuntimeError(
            "Requirement failed: all((F(rows[j + 1]['minimum']) < F(rows[j]['minimum']) for j in range(len(rows) - 1)))"
        )
    if not all((not row['ordinary_integer'] for row in rows)):
        raise RuntimeError(
            "Requirement failed: all((not row['ordinary_integer'] for row in rows))"
        )
    out = dict(
        parameters=dict(r_min=13, r_max=100, target_period_multiplier_bound=6),
        cutoff_below_17=threshold,
        rows=rows,
    )
    output_path('period_family.json').write_text(json.dumps(out, indent=2) + '\n')
    print('cutoff_below_17', threshold, flush=True)
    for j, h in enumerate(maps):
        count = {}
        for row in rows:
            st = row['targets'][j]['status']
            count[st] = count.get(st, 0) + 1
        print('H', list(map(str, h)), count, flush=True)
    print('r13', rows[0], flush=True)
    return out


if __name__ == '__main__':
    run()
