"""Reconstruct the full integer image in the actual repeated-root witness."""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, lcm
from pathlib import Path

import sympy as sp
from flint import fmpq, fmpq_mat, fmpz_mat

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def ck(ok: bool, label: str) -> None:
    """Require an exact condition, including under optimized Python."""
    if not CHECKER.check(label, bool(ok)):
        raise ArithmeticError(label)


def v2(value: int) -> int:
    """Return the finite binary order of a nonzero integer."""
    value = abs(value)
    if value == 0:
        raise ValueError('zero has no finite binary order')
    return (value & -value).bit_length() - 1


def actual_banks(seed: int, count: int) -> tuple[list[int], list[int], list[int]]:
    """Read runs using individual shortcut steps, without a reset formula."""
    depths, gaps, banks = [], [], []
    x = seed
    for _ in range(count):
        ck(x > 0 and x % 2 == 1, 'positive odd actual anchor')
        start = x
        depth = gap = 0
        while x % 2:
            x = (3 * x + 1) // 2
            depth += 1
        while x % 2 == 0:
            x //= 2
            gap += 1
        ck(depth == v2(start + 1), 'run depth from actual shortcut steps')
        depths.append(depth)
        gaps.append(gap)
        banks.append((start + 1) // 2**depth)
    return depths, gaps, banks


def image(seed: int, order: int) -> tuple[sp.Matrix, dict[str, int]]:
    """Build all source-kernel minors and their full normalized integer span."""
    n, columns, offset, stride = order, 3 * order, 3, 3
    last = offset + n - 1 + stride * (columns - 1)
    depths, gaps, banks = actual_banks(seed, last + 2)
    bank = banks[0]
    odd_sum = clock = toll = gap_sum = tail_depth = 0
    aa, bb = [], []
    for j in range(last + 1):
        ck(
            3 ** depths[j] * banks[j] + 2 ** gaps[j] - 1
            == 2 ** (gaps[j] + depths[j + 1]) * banks[j + 1],
            'exact bank equation',
        )
        toll = 3 ** depths[j] * toll + (2 ** gaps[j] - 1) * 2**clock
        odd_sum += depths[j]
        clock += gaps[j] + depths[j + 1]
        if j:
            tail_depth += depths[j]
        aa.append(Fraction(-(3**odd_sum), 2**tail_depth))
        bb.append(Fraction(-toll, 2**tail_depth))
        gap_sum += gaps[j]
        ck(
            aa[-1] * bank + bb[-1] == -(2 ** (gap_sum + depths[j + 1])) * banks[j + 1],
            'complete elimination at the same original bank',
        )
        if j:
            ck(
                aa[j] == Fraction(3, 2) ** depths[j] * aa[j - 1]
                and bb[j]
                == Fraction(3, 2) ** depths[j] * bb[j - 1]
                - (2 ** gaps[j] - 1) * 2 ** (gap_sum - gaps[j]),
                'composed endpoints agree with stated recurrence',
            )
    rows = []
    for i in range(n):
        source = []
        for k in range(columns):
            j = offset + i + stride * k
            source.append(aa[j] / aa[j - 3] * bb[j - 3] - bb[j])
        denominator = lcm(*(x.denominator for x in source))
        raw = [int(x * denominator) for x in source]
        content = gcd(*raw)
        ck(content != 0, 'source row is nonzero')
        rows.append([x // content for x in raw])
    source_matrix = fmpz_mat(rows)
    hermite, transform = source_matrix.transpose().hnf(transform=True)
    ck(transform * source_matrix.transpose() == hermite, 'Hermite identity')
    ck(abs(int(transform.det())) == 1, 'Hermite transformation is unimodular')
    zero_rows = [i for i in range(columns) if all(hermite[i, j] == 0 for j in range(n))]
    kernel = fmpz_mat(
        [[transform[i, j] for j in range(columns)] for i in zero_rows]
    ).lll()
    rank = kernel.nrows()
    ck(rank >= n, 'enough source-kernel columns for maximal minors')
    ck(
        source_matrix * kernel.transpose() == fmpz_mat(n, rank),
        'all kernel vectors annihilate every source row',
    )
    rawa = [[aa[offset + i + stride * j] for j in range(columns)] for i in range(n)]
    rawb = [[bb[offset + i + stride * j] for j in range(columns)] for i in range(n)]
    denominator = lcm(*(x.denominator for row in rawa + rawb for x in row))
    a = fmpz_mat([[int(denominator * x) for x in row] for row in rawa])
    b = fmpz_mat([[int(denominator * x) for x in row] for row in rawb])
    a = a * kernel.transpose()
    b = b * kernel.transpose()
    inverse = fmpq_mat(
        [[fmpq(t) ** j for j in range(n + 1)] for t in range(n + 1)]
    ).inv()
    coefficients = []
    for selected in combinations(range(rank), n):
        values = [
            [
                int(
                    fmpz_mat(
                        [[b[i, j] + t * a[i, j] for j in selected] for i in range(n)]
                    ).det()
                )
            ]
            for t in range(n + 1)
        ]
        coeff = inverse * fmpq_mat(values)
        ck(
            all(coeff[j, 0].denominator == 1 for j in range(n + 1)),
            'interpolated determinant has integer coefficients',
        )
        coefficients.append([int(coeff[j, 0]) for j in range(n + 1)])
    ck(len(coefficients) == comb(rank, n), 'every maximal minor included')
    full = fmpz_mat(coefficients).hnf()
    newrows = [
        [int(full[i, j]) for j in range(n + 1)]
        for i in range(full.nrows())
        if any(full[i, j] for j in range(n + 1))
    ]
    if newrows:
        content = gcd(*(x for row in newrows for x in row))
        result = sp.Matrix([[x // content for x in row] for row in newrows])
        ck(gcd(*(int(x) for x in result)) == 1, 'one full global content division')
    else:
        result = sp.zeros(0, n + 1)
    return result, {
        'seed': seed,
        'original_bank': bank,
        'initial_depth': depths[0],
        'last_index': last,
        'kernel_rank': rank,
        'minor_count': len(coefficients),
        'image_rank': len(newrows),
    }


def same_lattice(left: sp.Matrix, right: sp.Matrix) -> bool:
    """Test both integral inclusions of two nonsingular square row bases."""
    if left.shape != right.shape or left.rows != left.cols:
        return False
    if left.det() == 0 or right.det() == 0:
        return False
    return all(x.q == 1 for x in left * right.inv()) and all(
        x.q == 1 for x in right * left.inv()
    )


def controls() -> None:
    """Retain the seed-seven image and actual positive cyclic controls."""
    seven, _ = image(7, 2)
    ck(seven.rows == 0, 'seed-seven minor image is zero, so its root survives')
    for multiplier, sign, cycle in (
        (3, -1, (5, 7, 10)),
        (5, 1, (13, 33, 83, 208, 104, 52, 26)),
    ):
        for i, x in enumerate(cycle):
            y = (multiplier * x + sign) // 2 if x % 2 else x // 2
            ck(y == cycle[(i + 1) % len(cycle)], 'positive cyclic control retained')


def main() -> int:
    """Recompute the witness and its full-domain root-forcing inequalities."""
    evidence_parser(__doc__, quick=False).parse_args()
    basis, report = image(837799, 6)
    ck(
        report
        == {
            'seed': 837799,
            'original_bank': 104725,
            'initial_depth': 3,
            'last_index': 59,
            'kernel_rank': 12,
            'minor_count': 924,
            'image_rank': 7,
        },
        'fixed actual grid and image dimensions',
    )
    data = json.loads((Path(__file__).parent / 'assets/image_basis.json').read_text())
    ck(
        isinstance(data, list)
        and len(data) == 7
        and all(
            isinstance(row, list) and len(row) == 7 and all(type(x) is int for x in row)
            for row in data
        ),
        'retained basis consists of seven integer coefficient rows',
    )
    saved = sp.Matrix(data)
    ck(same_lattice(basis, saved), 'both integral inclusions for retained basis')
    perturbed = saved.copy()
    for j in range(7):
        perturbed[0, j] *= 2
    ck(not same_lattice(basis, perturbed), 'proper-index perturbation rejected')
    delta = abs(int(basis.det()))
    bound = int(sp.integer_nthroot(delta, 6)[0])
    height = 77 * bound
    bank = report['original_bank']
    values = [sum(int(basis[i, j]) * bank**j for j in range(7)) for i in range(7)]
    derivatives = [
        sum(j * int(basis[i, j]) * bank ** (j - 1) for j in range(1, 7))
        for i in range(7)
    ]
    value_order, derivative_order = v2(gcd(*values)), v2(gcd(*derivatives))
    ck(delta.bit_length() == 4902, 'exact index bit length')
    ck(bound**6 <= delta < (bound + 1) ** 6, 'exact volume size budget')
    ck((value_order, derivative_order) == (1106, 892), 'exact two evaluation ideals')
    ck(2**value_order > height * bank**6, 'entire short range must vanish')
    ck(
        2**derivative_order * (bank - 1) > height * bank**5,
        'entire short range must have a double root',
    )
    controls()
    report.update(
        index_bits=delta.bit_length(),
        value_order=value_order,
        derivative_order=derivative_order,
        escape_bound_bits=height.bit_length(),
    )
    print(json.dumps(report, sort_keys=True))
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
