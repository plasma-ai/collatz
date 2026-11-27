"""Both-sign five- and seven-factor closure of the retained arity witness."""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations_with_replacement
from math import prod
from pathlib import Path

from .checks import factor, need

ROOT = Path(__file__).resolve().parents[1] / 'output'


def run(max_positive):
    src = json.loads((ROOT / 'P2375_both.json').read_text())
    ns, aa = src['states'], src['exponents']
    initial = [Fraction(3 * n + 1, 3 * n) for n in ns]
    S = set(src['support'])
    current = {
        r: tuple(int(i == j) for i in range(len(ns))) for j, r in enumerate(initial)
    }
    stages = [len(current)]
    witnesses = []
    tested = set()
    while True:
        old = list(current)
        added = {}
        for p in range(2, max_positive + 1):
            positives = [
                (cs, prod(cs, start=Fraction(1)))
                for cs in combinations_with_replacement(old, p)
            ]
            negatives = [
                (cs, prod(cs, start=Fraction(1)))
                for cs in combinations_with_replacement(old, p - 1)
            ]
            for plus, P in positives:
                for minus, Q in negatives:
                    if set(plus) & set(minus):
                        continue
                    key = (plus, minus)
                    if key in tested:
                        continue
                    tested.add(key)
                    r = P / Q
                    if (
                        r in current
                        or r in added
                        or abs(r.numerator - r.denominator) != 1
                    ):
                        continue
                    x, y = r.numerator, r.denominator
                    if x % 2 or y % 2 == 0 or y % 3 or y % 9 == 0:
                        continue
                    h = tuple(
                        sum(current[z][j] for z in plus)
                        - sum(current[z][j] for z in minus)
                        for j in range(len(ns))
                    )
                    E = sum(a * b for a, b in zip(aa, h))
                    need(sum(h) == 1 and E > 0, 'weight-one eligibility')
                    need(
                        prod((z**v for z, v in zip(initial, h)), start=Fraction(1))
                        == r,
                        'exact original source product',
                    )
                    need(set(factor(x)) | set(factor(y)) <= S, 'fixed support')
                    row = dict(
                        n=y // 3,
                        sign=x - y,
                        exponent=E,
                        next=x // 2**E,
                        h=h,
                        plus=list(map(str, plus)),
                        minus=list(map(str, minus)),
                        arity=2 * p - 1,
                    )
                    need(
                        3 * row['n'] + row['sign'] == 2**E * row['next']
                        and row['next'] % 2,
                        'actual unit row',
                    )
                    witnesses.append(row)
                    added[r] = h
        if not added:
            break
        current.update(added)
        stages.append(len(current))
        need(len(current) < 100, 'explicit safety cap')
    out = dict(
        max_arity=2 * max_positive - 1,
        stages=stages,
        tested_products=len(tested),
        complete_for_this_arity=True,
        new_rows=witnesses,
        positive_inputs=sorted(r.denominator // 3 for r in current if r > 1),
        negative_inputs=sorted(r.denominator // 3 for r in current if r < 1),
    )
    (ROOT / f'P2375_signed_arity_{2 * max_positive - 1}.json').write_text(
        json.dumps(out, indent=2) + '\n'
    )
    print(out, flush=True)


if __name__ == '__main__':
    run(3)
    run(4)
