"""Exact valuation ranks and the coordinate-budget counterexample."""

import json
from fractions import Fraction
from pathlib import Path

from sympy import Matrix, factorint

from .first_tests import need

ROOT = Path(__file__).resolve().parents[1] / 'output'


def valuations(q):
    q = Fraction(q)
    out = {int(p): int(e) for p, e in factorint(abs(q.numerator)).items()}
    for p, e in factorint(q.denominator).items():
        out[int(p)] = out.get(int(p), 0) - int(e)
    return out


def rank(vals):
    vecs = [valuations(q) for q in vals]
    ps = sorted(set().union(*(set(v) for v in vecs)))
    return Matrix([[v.get(p, 0) for v in vecs] for p in ps]).rank()


def pair_rank(pairs):
    vecs = [(valuations(a), valuations(b)) for a, b in pairs]
    ps = sorted(set().union(*(set(a) | set(b) for a, b in vecs)))
    return Matrix(
        [[a.get(p, 0) for a, b in vecs] for p in ps]
        + [[b.get(p, 0) for a, b in vecs] for p in ps]
    ).rank()


def main():
    inp = json.loads((ROOT / 'first_tests.json').read_text())
    out = {}
    for name, record in inp.items():
        if 'all_rows' not in record:
            continue
        m, c = record['m'], record['c']
        rows = [(Fraction(n), e, Fraction(y)) for n, e, y in record['rows']]
        coords = (
            [Fraction(2), Fraction(m)]
            + [n for n, e, y in rows]
            + [y for n, e, y in rows]
        )
        source_pairs = [(-m * n / c, (m * n + c) / c) for n, e, y in rows]
        targets = [
            (Fraction(-m * z['input'], c), Fraction(m * z['input'] + c, c))
            for z in record['all_rows']
        ]
        r = rank(coords)
        rr = rank([Fraction(m * n + c, m * n) for n, e, y in rows])
        rt = rank(coords + [q for ab in targets for q in ab])
        out[name] = dict(
            coordinate_rank=r,
            ratio_rank=rr,
            source_pair_rank=pair_rank(source_pairs),
            union_coordinate_rank=rt,
            source_and_output_pair_rank=pair_rank(source_pairs + targets),
        )
        print(name, out[name], flush=True)

    # Exact separating character for the actual five-row path from 143.
    def character(q):
        v = valuations(q)
        return v.get(13, 0) - v.get(11, 0) - v.get(7, 0)

    states = [143, 215, 323, 485, 91, 137]
    need(all(character(q) == 0 for q in [2, 3] + states), 'source character vanishes')
    need(character(1507) == character(2261) == -1, 'new coordinate character')
    rs = [Fraction(430, 429), Fraction(646, 645), Fraction(274, 273)]
    R = rs[0] * rs[1] / rs[2]
    need(R == Fraction(4522, 4521), 'accepted ratio identity')
    need(character(R) == 0 and 4522 - 4521 == 1, 'supported acceptance')
    out['separating_character'] = dict(
        states=states,
        coefficients={'13': 1, '11': -1, '7': -1},
        input=1507,
        output=2261,
        new_character=-1,
        ratio=str(R),
        ratio_character=0,
    )
    need(
        out['path143']['union_coordinate_rank'] > out['path143']['coordinate_rank'],
        'strict rank growth despite a ratio in the original group',
    )
    (ROOT / 'rank_budget.json').write_text(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
