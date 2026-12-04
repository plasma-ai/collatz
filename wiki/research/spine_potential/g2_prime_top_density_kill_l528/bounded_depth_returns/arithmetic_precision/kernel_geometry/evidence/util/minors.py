"""Test the exact tropical minor divisor and the relevant countercontrols."""

from checks import CHECKER, require, write_output
import json
import random
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from pathlib import Path
from flint import fmpz_mat
from rows import make_rows
from lattices import basis_and_content, vp


def tropical(exps, hi, n, ell):
    sums = []
    for k in range(ell + 1):
        cols = [n + 1 - i if i <= k else ell - i for i in range(1, ell + 1)]
        sums.append(sum((exps[i - 1][j] for i, j in enumerate(cols, 1))))
    return (2 * (sum(hi) - max(sums)), sums)


def check_small(n, bits):
    ell, m = (n // 2, 9 * n)
    start = m - n + 2
    eps = lambda j: bits[j - start] if start <= j < start + len(bits) else 0
    rows, es, hi, _, _ = make_rows(n, eps, first=1, last=ell)
    r3, sums = tropical(es, hi, n, ell)
    brute_max = max(
        (
            sum((es[i][j] for i, j in enumerate(cols)))
            for cols in permutations(range(n + 1), ell)
        )
    )
    require(r3 == 2 * (sum(hi) - brute_max), 'r3 == 2 * (sum(hi) - brute_max)')
    minors = [
        int(fmpz_mat([[row[j] for j in cols] for row in rows]).det())
        for cols in combinations(range(n + 1), ell)
    ]
    require(
        all((v == 0 or vp(v, 3) >= r3 for v in minors)),
        'all((v == 0 or vp(v, 3) >= r3 for v in minors))',
    )
    return 1


def main():
    out = {'complete': [], 'large': [], 'controls': {}}
    for n in (4, 6):
        count = sum(
            (check_small(n, bits) for bits in product((0, 1), repeat=n + n // 2))
        )
        out['complete'].append(dict(n=n, profiles=count, failures=0))
        print(out['complete'][-1], flush=True)
    rng = random.Random(2901)
    for n in (12, 24, 32):
        table = [rng.randrange(2) for _ in range(12 * n + 100)]
        for label, eps in [
            ('zero', lambda j: 0),
            ('digit_parity', lambda j: j.bit_count() % 2),
            ('random', lambda j: table[j]),
        ]:
            ell = n // 2
            rows, es, hi, _, _ = make_rows(n, eps, first=1, last=ell)
            r3, _ = tropical(es, hi, n, ell)
            _, g, ga, gb = basis_and_content(rows)
            require(vp(g, 3) >= r3, 'vp(g, 3) >= r3')
            result = dict(
                n=n,
                label=label,
                tropical_v3=r3,
                actual_gcd_v3=vp(g, 3),
                prime_to_3_content_bits=(g // 3 ** vp(g, 3)).bit_length(),
            )
            if label == 'random':
                result['local_bits'] = table[8 * n + 2 : 9 * n + ell + 2]
            out['large'].append(result)
            print(result, flush=True)
    n = 4
    eps = lambda j: int(j == 9 * n + 1)
    _, es, _, lo, _ = make_rows(n, eps, first=1, last=3)
    real2 = [[Q(8, 9) ** (es[i][j + 1] - lo[i]) for j in range(2)] for i in range(2)]
    require(
        real2 == [[Q(1), Q(1)], [Q(1), Q(1)]], 'real2 == [[Q(1), Q(1)], [Q(1), Q(1)]]'
    )
    out['controls']['singular_real_principal_block'] = [
        [str(v) for v in r] for r in real2
    ]
    geo = fmpz_mat(
        [[8 ** (n + i - j) * 9**j for j in range(n + 1)] for i in range(1, 3)]
    )
    require(geo.rank() == 1, 'geo.rank() == 1')
    out['controls']['geometric_series_rank'] = 1
    rows, _, _, _, _ = make_rows(4, lambda j: 0, first=1, last=2)
    fixed = [9, -17, 9, 0, 0]
    require(
        all((sum((x * y for x, y in zip(row, fixed))) == 0 for row in rows)),
        'all((sum((x * y for x, y in zip(row, fixed))) == 0 for row in rows))',
    )
    out['controls']['nested_supports_do_not_imply_independence'] = fixed
    for p, c, orbit in [
        (3, -1, [5, 7, 10]),
        (5, 1, [1, 3, 8, 4, 2]),
        (5, 1, [13, 33, 83, 208, 104, 52, 26]),
    ]:

        def step(x):
            return (p * x + c) // 2 if x % 2 else x // 2

        require(
            all((step(x) == orbit[(i + 1) % len(orbit)] for i, x in enumerate(orbit))),
            'all((step(x) == orbit[(i + 1) % len(orbit)] for i, x in enumerate(orbit)))',
        )
    require(
        3**991 < 2**1620 and 5**82 > 2**135,
        '3 ** 991 < 2 ** 1620 and 5 ** 82 > 2 ** 135',
    )
    out['controls']['signed_and_quinary_cycles_survive'] = True
    write_output('minors', out)


if __name__ == '__main__':
    main()
    raise SystemExit(CHECKER.finish())
