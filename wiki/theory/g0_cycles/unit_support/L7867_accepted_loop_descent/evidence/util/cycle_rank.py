"""Check the affine-valuation consequence and the exact two-state controls."""

import json
from fractions import Fraction
from pathlib import Path

from sympy import Matrix

from .first_tests import literal, need
from .raw_graphs import cycle_value
from .ray_budget import valuations

ROOT = Path(__file__).resolve().parents[1] / 'output'


def rank_record(rows, m, c):
    need(rows[-1][2] == rows[0][0], 'closed source')
    need(all(m * n + c == 2**e * y for n, e, y in rows), 'literal cyclic equations')
    states = [Fraction(n) for n, e, y in rows]
    vv = [valuations(n) for n in states]
    pp = sorted(set().union(*(v.keys() for v in vv)))
    differences = [[v.get(p, 0) - vv[0].get(p, 0) for p in pp] for v in vv[1:]]
    d = Matrix(differences).rank() if differences else 0
    ratios = [Fraction(m * n + c, m * n) for n, e, y in rows]
    rv = [valuations(r) for r in ratios]
    rp = sorted(set().union(*(v.keys() for v in rv)))
    r = Matrix([[v.get(p, 0) for p in rp] for v in rv]).rank()
    need(r >= d + 1, 'ratio rank dominates affine state rank plus one')
    return dict(
        states=list(map(str, states)),
        word=[e for n, e, y in rows],
        affine_state_rank=d,
        ratio_rank=r,
        ordinary_integer_unit=abs(c) == 1 and all(n.denominator == 1 for n in states),
    )


def main():
    out = {}
    for name, n, m, c in [
        ('T1', 1, 3, 1),
        ('M5', 5, 3, -1),
        ('M17', 17, 3, -1),
        ('F13', 13, 5, 1),
        ('F17', 17, 5, 1),
        ('F1', 1, 5, 1),
    ]:
        out[name] = rank_record(literal(n, m, c), m, c)
    ns = [65, 121, 205, 331]
    es = [1, 1, 1, 4]
    out['R47'] = rank_record(
        [(Fraction(ns[i], 47), es[i], Fraction(ns[(i + 1) % 4], 47)) for i in range(4)],
        3,
        1,
    )
    out['Q47'] = rank_record([(ns[i], es[i], ns[(i + 1) % 4]) for i in range(4)], 3, 47)
    out['Q7'] = rank_record([(5, 1, 11), (11, 3, 5)], 3, 7)
    two = []
    # For a positive unit two-row cycle, 9 < 2^(a+b) <= 16, so a+b=4.
    for a in range(1, 4):
        b = 4 - a
        D, C, xs = cycle_value([a, b], 3, 1)
        need(D == 7, 'two-row conductor')
        two.append(
            dict(
                word=[a, b],
                states=list(map(str, xs)),
                integral=all(x.denominator == 1 for x in xs),
            )
        )
    need([x['word'] for x in two if x['integral']] == [[2, 2]], 'only repeated one')
    out['positive_unit_two_row_words'] = two
    for name, z in out.items():
        if isinstance(z, dict):
            print(
                name,
                'affine state rank',
                z['affine_state_rank'],
                'ratio rank',
                z['ratio_rank'],
                'ordinary unit',
                z['ordinary_integer_unit'],
                flush=True,
            )
    print('two-row positive unit words', two, flush=True)
    (ROOT / 'cycle_rank.json').write_text(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
