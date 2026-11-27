"""Exact first tests of a recursive auxiliary series and source interfaces."""
from checks import OUT, ASSETS, require
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import itertools
import json
HERE = Path(__file__).resolve().parent

def bit(j):
    return j.bit_count() % 2

def recursive_series_test(limit):
    lhs = {(n * n, n): bit(n) for n in range(limit) if bit(n)}
    rhs = defaultdict(int)
    for m in range((limit + 1) // 2):
        if 2 * m < limit:
            rhs[4 * m * m, 2 * m] += bit(m)
        if 2 * m + 1 < limit:
            rhs[4 * m * m + 4 * m + 1, 2 * m + 1] += 1 - bit(m)
    rhs = {k: v for k, v in rhs.items() if v}
    require(lhs == rhs, 'auxiliary_first_tests: lhs == rhs')
    return dict(cutoff=limit, nonzero_terms=len(lhs))

def run_series_test(d, L):
    q = F(2, 3)
    runs = [d + j + bit(j) for j in range(2 * L)]
    sigma = 0
    direct = F(0)
    for j, r in enumerate(runs):
        sigma += r
        direct += 2 ** j * q ** sigma
    odd = sum((F(4 ** n, 2) * q ** (2 * n * n + 2 * d * n) for n in range(1, L + 1)))
    even = sum((4 ** n * q ** (2 * n * n + (2 * d + 2) * n + d) * (1 + (q - 1) * bit(n)) for n in range(L)))
    require(direct == odd + even, 'auxiliary_first_tests: direct == odd + even')
    require(all((3 * v < 5 * u + 2 for u, v in zip(runs, runs[1:]))), 'auxiliary_first_tests: all((3 * v < 5 * u + 2 for u, v in zip(runs, runs[1:])))')
    return dict(initial_depth=d, runs=2 * L, exact_identity=True)

def main():
    point = (9, 3, 4)
    require(sum(point) == 16, 'auxiliary_first_tests: sum(point) == 16')
    require(all((sum((point[i] for i in range(3) if mask >> i & 1)) > 0 for mask in range(1, 8))), 'auxiliary_first_tests: all((sum((point[i] for i in range(3) if mask >> i & 1)) > 0 for mask in range(1, 8)))')
    require(3 * point[1] == point[0], 'auxiliary_first_tests: 3 * point[1] == point[0]')
    require(sum(point) == 4 * point[1] + point[2], 'auxiliary_first_tests: sum(point) == 4 * point[1] + point[2]')
    require(not any((sum((a * b for a, b in zip(co, point))) == 0 for co in itertools.product((-1, 0, 1), repeat=3) if any(co))), 'auxiliary_first_tests: not any((sum((a * b for a, b in zip(co, point))) == 0 for co in itertools.product((-1, 0, 1), repeat=3) if any(co)))')
    require(3 ** 2 * 3 + 1 == 2 ** 2 * 7, 'auxiliary_first_tests: 3 ** 2 * 3 + 1 == 2 ** 2 * 7')
    require(3 ** 3 * 1 + 1 == 2 ** 2 * 7, 'auxiliary_first_tests: 3 ** 3 * 1 + 1 == 2 ** 2 * 7')
    require(3 ** 2 * 1 - 1 == 2 ** 3 * 1, 'auxiliary_first_tests: 3 ** 2 * 1 - 1 == 2 ** 3 * 1')
    data = dict(recursive=[recursive_series_test(n) for n in (1, 2, 7, 32, 128)], split=[run_series_test(d, L) for d in (4, 8) for L in (4, 8, 16)], evertse_point=list(point), source_unit_correction=True, controls=True)
    (OUT / 'auxiliary_first_tests.json').write_text(json.dumps(data, indent=2) + '\n')
    print(json.dumps(data, indent=2))
if __name__ == '__main__':
    main()
