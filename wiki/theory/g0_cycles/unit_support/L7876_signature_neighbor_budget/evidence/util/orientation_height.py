"""First tests of sign, height, and literal successor repairs.

Every accepted output is verified by its actual source product and integer
unit equation. The finite search makes no universal negative assertion.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations_with_replacement
from math import prod
from pathlib import Path

from .checks import factor, literal, need, step

ROOT = Path(__file__).resolve().parents[1] / 'output'


def row_product(ns, aa, plus, minus):
    E = sum(aa[i] for i in plus) - sum(aa[i] for i in minus)
    if E <= 0:
        return None
    top = prod(3 * ns[i] + 1 for i in plus) * prod(3 * ns[i] for i in minus)
    bot = prod(3 * ns[i] for i in plus) * prod(3 * ns[i] + 1 for i in minus)
    difference = top - bot
    if difference == 0 or bot % abs(difference):
        return None
    Q = bot // abs(difference)
    sign = 1 if difference > 0 else -1
    P = Q + sign
    need(
        Q % 3 == 0 and Q % 2 and Q % 9 and P % 2**E == 0, 'eligible ordinary valuation'
    )
    n, y = Q // 3, P // 2**E
    need(n % 2 and y % 2 and 3 * n + sign == 2**E * y, 'literal equation')
    return dict(n=n, sign=sign, exponent=E, next=y)


def search():
    counts = dict(
        paths=0,
        candidates=0,
        accepted=0,
        negative=0,
        new_positive=0,
        new_positive_below_parent_max=0,
        new_positive_below_parent_min=0,
        new_to_path_below_parent_min=0,
        new_to_path_below_path_min=0,
    )
    witnesses = {}
    for start in range(5, 20001, 2):
        if start % 3 == 0:
            continue
        ns, aa, end = literal(start, length=12)
        counts['paths'] += 1
        k = len(ns)
        for plus in combinations_with_replacement(range(k), 2):
            for neg in range(k):
                if neg in plus:
                    continue
                counts['candidates'] += 1
                row = row_product(ns, aa, plus, [neg])
                if row is None:
                    continue
                counts['accepted'] += 1
                used = [ns[i] for i in plus] + [ns[neg]]
                witness = dict(
                    start=start,
                    states=ns,
                    exponents=aa,
                    endpoint=end,
                    plus=list(plus),
                    minus=[neg],
                    parents=used,
                    output=row,
                )
                if row['sign'] == -1:
                    counts['negative'] += 1
                    witnesses.setdefault('opposite_sign', witness)
                elif row['n'] not in used:
                    counts['new_positive'] += 1
                    witnesses.setdefault('new_positive', witness)
                    if row['n'] < max(used):
                        counts['new_positive_below_parent_max'] += 1
                        witnesses.setdefault('below_max', witness)
                    if row['n'] < min(used):
                        counts['new_positive_below_parent_min'] += 1
                        witnesses.setdefault('below_min', witness)
                        if row['n'] not in ns:
                            counts['new_to_path_below_parent_min'] += 1
                            witnesses.setdefault(
                                'new_to_path_below_parent_min', witness
                            )
                    if row['n'] < min(ns):
                        counts['new_to_path_below_path_min'] += 1
                        witnesses.setdefault('new_to_path_below_path_min', witness)
    return dict(counts=counts, witnesses=witnesses)


def negative_cycle_outputs():
    d = json.loads((ROOT / 'M17.json').read_text())
    support = set(d['support'])
    ns, aa = d['states'], d['exponents']
    ratios = [Fraction(3 * n - 1, 3 * n) for n in ns]
    rows = []
    for row in d['accepted']['1']:
        n, E, y = row['n'], row['exponent'], row['next']
        need(
            sum(row['h']) == 1 and sum(a * h for a, h in zip(aa, row['h'])) == E,
            'weight and exponent',
        )
        need(
            prod((r**h for r, h in zip(ratios, row['h'])), start=Fraction(1))
            == Fraction(3 * n + 1, 3 * n),
            'direct counterexample product',
        )
        successor, e = step(y)
        newprimes = sorted(set(factor(successor)) - support)
        rows.append(
            dict(
                **row,
                following_row=[y, e, successor],
                new_primes=newprimes,
                input_factors=factor(n),
                output_factors=factor(y),
            )
        )
    return dict(
        source_states=ns,
        source_exponents=aa,
        support=sorted(support),
        positive_rows=rows,
    )


def main():
    out = dict(negative_cycle=negative_cycle_outputs(), positive_path_search=search())
    (ROOT / 'orientation_height.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
