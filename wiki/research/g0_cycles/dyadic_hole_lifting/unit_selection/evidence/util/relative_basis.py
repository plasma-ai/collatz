"""Test a column-module basis instead of an absolute unit determinant."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd
from .formal_quotient import matrix, solve, norm, strip, need
from .cross_block import reconstruct


def run():
    out = []
    for w in ([1] * 4 + [4], [1] * 3 + [4] + [1] * 5 + [4]):
        xs, d, ns = reconstruct(w)
        H = max(((n // d).bit_length() - 1 for n in ns))
        ls = [1 << H - ((n // d).bit_length() - 1) for n in ns]
        columns, seam = matrix(w, ls)
        minors = []
        for ids in combinations(range(len(w)), 4):
            _, det = solve([columns[i] for i in ids], [0] * 4)
            if det:
                minors.append(strip(det.numerator))
        rank = 4 if minors else 3
        found = None
        for rows in combinations(range(4), rank):
            for ids in combinations(range(len(w)), rank):
                cs = [[columns[j][i] for i in rows] for j in ids]
                _, det = solve(cs, [0] * rank)
                if not det:
                    continue
                reps = []
                for col in columns:
                    v, _ = solve(cs, [col[i] for i in rows])
                    if any((strip(z.denominator) != 1 for z in v)):
                        break
                    if any(
                        (
                            sum((z * columns[j][i] for j, z in zip(ids, v))) != col[i]
                            for i in range(4)
                        )
                    ):
                        break
                    reps.append(v)
                if len(reps) == len(w):
                    found = {
                        'rows': rows,
                        'pivots': ids,
                        'determinant': str(det),
                        'all_column_coordinates': [[str(z) for z in v] for v in reps],
                    }
                    break
            if found:
                break
        need(found is not None, 'relative column basis first test')
        if rank == 4:
            need(
                gcd(*minors) == 7 and 1 not in minors,
                'absolute unit-pivot assertion is false',
            )
        out.append(
            {
                'word': w,
                'minimum': str(min(xs)),
                'denominator': d,
                'rank': rank,
                'nonzero_four_minors': len(minors),
                'four_minor_gcd': gcd(*minors) if minors else None,
                'absolute_unit_four_minor': 1 in minors,
                'relative_basis': found,
            }
        )
    return out
