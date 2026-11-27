"""Exact finite parity-coset evidence; see the adjacent evidence page.

Regenerates original binary matrices, integral kernels and dual certificates.
Full coverage takes under ten minutes and 4 GiB using python-flint.
--quick omits orders 9 and 12 and the larger auxiliary dual checks.
No output files are written. All obligations remain active under python -O.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import flint
from util.audit_lattice import audit
from util.content_boundary import main as content_check
from util.curvature import run as curvature_check
from util.dilation import run as dilation_check
from util.gelfond import eqmat, sat_kernel, setup
from util.layer_tests import run as layer_check
from util.odd_dual import run as coset_check
from util.persistence import run as persistence_check

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def bounded_check():
    data = json.loads((ASSETS / 'odd_representative_tm6.json').read_text())
    n, degree = 6, 45
    _, columns, exponents = setup(n, 'tm')
    basis, rank = sat_kernel(exponents, degree)
    equations = eqmat(exponents, degree)
    require((equations * basis.transpose()).is_zero(), 'original equations')
    hermite = basis.transpose().hnf()
    require(all(abs(int(hermite[j, j])) == 1 for j in range(rank)), 'saturation')
    a = data['bounded_representative']
    require(len(a) == len(columns) * (degree + 1), 'entire representative')
    require(max(map(abs, a)) == 4, 'height four')
    require(
        all(x % 2 == int(j == n * (degree + 1)) for j, x in enumerate(a)),
        'specified parity',
    )
    aa = flint.fmpq_mat([a])
    gram = flint.fmpq_mat(basis * basis.transpose())
    projection = (
        aa * flint.fmpq_mat(basis.transpose()) * gram.inv() * flint.fmpq_mat(basis)
    )
    square = (projection * projection.transpose())[0, 0]
    num, den = map(int, data['certificate_norm_squared'])
    require(square == 4 * flint.fmpq(num, den), 'exact finite projection')
    require(
        0 < square < flint.fmpq(1, len(columns) ** n), 'violates direct bulk transfer'
    )


def literal_bezout_check():
    data = json.loads((ASSETS / 'curvature.json').read_text())
    from util.curvature import monomial_determinant

    x = flint.fmpz_poly([0, 1])
    bits = [0] * 115
    bits[105] = bits[106] = 1
    prefix = [0]
    for bit in bits:
        prefix.append(prefix[-1] + bit)

    def exponent(h):
        return h * (h - 1) // 2 + prefix[108 + h] - prefix[108]

    for item in data['cancellation_repair']:
        rows = item['order']
        minor = monomial_determinant(
            [
                [exponent(i - k) for k in item['first_bypassing_columns']]
                for i in range(1, rows + 1)
            ]
        )
        s = flint.fmpz_poly(item['bezout_s'])
        t = flint.fmpz_poly(item['bezout_t'])
        rhs = int(item['exact_bezout_rhs'])
        require(
            s * (1 + x - x * x) + t * minor == rhs, 'literal integer Bezout identity'
        )
        require(rhs % 2 == 1, 'odd clearing scalar retained')


def controls():
    for multiplier, offset, cycle in [
        (3, -1, [1]),
        (3, -1, [5, 7, 10]),
        (5, 1, [1, 3, 8, 4, 2]),
        (5, 1, [13, 33, 83, 208, 104, 52, 26]),
    ]:
        for a, b in zip(cycle, cycle[1:] + cycle[:1]):
            value = (multiplier * a + offset) // 2 if a % 2 else a // 2
            require(value == b, 'native shortcut cycle')
    require(2**524 < 5**330, 'negative multiplier-five leading margin')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    controls()
    bounded_check()
    literal_bezout_check()
    checker.check('controls and all literal witnesses', True)
    content_check()
    curvature_check()
    dilation_check()
    checker.check('content, curvature cancellation and dilation', True)
    for n, degrees, ranks in [
        (6, list(range(45, 53)), [2, 4, 6, 8, 10, 12, 14, 16])
    ] + ([] if args.quick else [(12, [155, 156, 157, 158], [1, 7, 13, 19])]):
        previous = None
        for degree, rank in zip(degrees, ranks):
            result, previous = persistence_check(n, 'tm', degree, previous)
            require(result['rank'] == rank, 'stated exact kernel rank')
            if n == 12 and degree == 155:
                sq = flint.fmpq(*map(int, result['coset_certificate_squared']))
                require(
                    sq == 1 / (4 * flint.fmpq(result['odd_witness_norm_squared'])),
                    'rank-one exact coset minimum',
                )
                require(
                    sq < flint.fmpq(1, 2 ** (6 * n * n)),
                    'first-degree quadratic bound is false',
                )
            if n == 6 and degree >= 47:
                require(result['two_sided_index'] == '1', 'index-one actual flags')
            print(json.dumps(result), flush=True)
            checker.check(
                f'original equations, saturation and coset at n={n}, L={degree}', True
            )
    for degree in [45, 50, 60, 70]:
        print(json.dumps(audit(6, 'tm', degree, flag=True)), flush=True)
    for degree in range(45, 51):
        print(json.dumps(layer_check(6, 'tm', degree)), flush=True)
    if not args.quick:
        zero = coset_check(9, 'p1010010101', 92)
        require(
            zero['dual_half_coset_minimum'] == 0,
            'zero character at period-ten degree 92',
        )
        print(json.dumps(coset_check(9, 'p1010010101', 93)), flush=True)
        for degree in [82, 84, 88]:
            print(json.dumps(audit(9, 'tm', degree, flag=True)), flush=True)
        print(json.dumps(audit(9, 'tm', 97, cheap=True)), flush=True)
        for degree in [84, 88]:
            print(json.dumps(layer_check(9, 'tm', degree)), flush=True)
    checker.check(
        'auxiliary dual and constant-image bounds in the selected coverage', True
    )
    print(
        'Reduced coverage: orders 9 and 12 omitted.'
        if args.quick
        else 'Full finite coverage completed.'
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
