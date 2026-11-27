"""Exact checks for integral terminal lifts and their failed shortcuts.

Run: uv run --no-sync python <this path>. Uses Python integers/Fractions and
single-threaded python-flint. Full coverage: all 4672 local words at n=2,3,4;
forward truncations at n=4,8,12,16,24,32; the degree-four mod-two counterexample
and degree-five integral repair; exact tagged residual witnesses at n=8,10,12;
the canonical n=32 complete-price failure; Gaussian examples n=25,32,40; and
the two n=24 adjugate examples. Expected runtime below five minutes, below
4 GiB. --quick reduces the exhaustive sweep to n=2, forward tests to n=4,8,
tagged witnesses to n=8, Gaussian tests to n=25, and adjugates to n=8. It keeps
the degree-four and canonical counterexamples. Finite checks do not prove a
cofinal height supplier. Failure checks remain active under python -O.
"""

from fractions import Fraction as F
import json
from pathlib import Path
import sys

import flint
from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / 'util'))

from common import int_rows, local_setup, mod2_rank, require, system
import adjugate
import canonical
import forward
import gaussian
import tagged
import tagged_rref

flint.ctx.threads = 1


def small_counterexample():
    case = json.loads((BASE / 'assets/mod2_lift.json').read_text())
    require(
        (case['n'], case['word'], case['L']) == (3, '001000100', 4),
        'Exact witness domain',
    )
    _, _, u = local_setup(3, 'bits:' + case['word'])
    exponents = [[u[i - k] for k in range(1, 7)] for i in range(1, 4)]
    require(
        exponents == case['exponents'], 'Exponent matrix reconstructed from the word'
    )
    _, rows, _, _ = system(3, 'bits:' + case['word'], degree_override=4)
    dense = [[row.get(j, 0) for j in range(5, 35)] for row in rows]
    require(
        flint.fmpz_mat(dense).rank() == 30 and mod2_rank(dense) == 29,
        'Degree-four rank obstruction over Q and F2',
    )
    vector = []
    for polynomial in case['mod2_polynomials']:
        vector.extend(polynomial + [0] * (5 - len(polynomial)))
    require(len(vector) == 30 and vector[15] == 1, 'Nonzero tail tag')
    require(
        all(sum(a * b for a, b in zip(row, vector)) % 2 == 0 for row in dense),
        'Complete mod-two polynomial identity',
    )
    _, repair_rows, columns, _ = system(3, 'bits:' + case['word'], degree_override=5)
    repair = case['repair_coefficients']
    require(len(repair) == columns and not any(repair[:6]), 'Repair retains R0=0')
    require(
        all(sum(a * repair[j] for j, a in row.items()) == 0 for row in repair_rows),
        'Complete integral degree-five repair',
    )
    require(
        sum(repair[6 * k] for k in range(7) if u[4 - k] == 0) == 1,
        'Integral repairing tail tag one',
    )
    for n, bits, low in ((3, '001000100', 4), (4, '000000000100', 9)):
        for degree, image in ((low, '0'), (low + 1, '1')):
            result = tagged.run(n, 'bits:' + bits, degree, zero_r0=True)
            require(
                result['tag_image_gcd'] == image,
                'Exact integral image and degree padding',
            )


def sweep(quick):
    count = 0
    for n in (2,) if quick else (2, 3, 4):
        for code in range(2 ** (3 * n)):
            result = tagged.run(n, 'bits:' + format(code, f'0{3 * n}b'), zero_r0=True)
            require(
                result['tag_image_gcd'] == '1',
                'Exact integral tag image for the local word',
            )
            count += 1
        print(f'    tagged local windows n={n}: {2 ** (3 * n)}', flush=True)
    require(count == (64 if quick else 4672), 'Declared complete local coverage')
    odd_core = '3519026696440610653958722066367264494529'
    for degree, image in ((39, odd_core), (40, '1')):
        result = tagged.run(8, 'period10', degree, zero_r0=True)
        require(result['tag_image_gcd'] == image, 'Odd nonunit image retained')


def forward_checks(quick):
    for n in (4, 8) if quick else (4, 8, 12, 16, 24, 32):
        for name in ('zero', 'tm', 'p10', 'rand'):
            _, residual, info = forward.lift(n, name)
            require(info['tag'] == 1, 'Forward free unit has tag one')
            if name == 'zero':
                require(
                    not any(x for row in residual for x in row),
                    'Constant-word exact termination',
                )
            elif name in ('tm', 'p10'):
                require(
                    info['first_residual'] == n * n + 1, 'Nonzero terminal residual'
                )
            if n == 32 and name in ('tm', 'p10'):
                require(
                    info['bits'] == {'tm': 943, 'p10': 926}[name],
                    'Full forward coefficient height',
                )
    rho = F(1, 16)
    bound = F(27, 4) * rho + F(65, 8) * rho**3 / (1 - 2 * rho**3)
    require(bound < F(7, 16), 'Uniform analytic norm estimate')
    require(3**41 < 2**65, 'Rational log bound in the complete consumer')
    # The quinary leading coefficient is negative, even using log2(5)>2.
    require(524 - 330 * 2 < 0 and 5 > 2**2, 'Multiplier-five full-price control')


def residual_witnesses(quick):
    expected = {
        (8, 'thue_morse'): (318, 513, 42, 244, 378),
        (8, 'period10'): (224, 426, 39, 140, 263),
        (10, 'thue_morse'): (822, 1136, 67, 643, 854),
        (10, 'period10'): (540, 855, 65, 312, 516),
        (12, 'thue_morse'): (1643, 2097, 98, 1272, 1580),
        (12, 'period10'): (1049, 1504, 91, 622, 908),
    }
    for (n, name), (
        poly_bits,
        value_bits,
        degree,
        low_poly,
        low_value,
    ) in expected.items():
        if quick and n > 8:
            continue
        for chosen, pb, vb in (
            (n * n, poly_bits, value_bits),
            (degree, low_poly, low_value),
        ):
            result = tagged_rref.run(n, name, chosen)
            witness = result['witness']
            require(witness is not None, 'Exact odd residual witness exists')
            require(
                witness['poly_bits'] == pb and witness['value_bits'] == vb,
                'Reconstructed complete coefficient and evaluated prices',
            )
            require(
                max(abs(x) for x in witness['coefficients']) <= 2 ** (16 * n * n),
                'The finite witness fits the polynomial budget',
            )
        print(f'    exact residual lifts {name} n={n}', flush=True)


def adjugate_checks(quick):
    for name in ('tm', 'p10'):
        result = adjugate.run(8 if quick else 24, name)
        if not quick:
            expected = {
                'tm': (396, 2306, 2967, 23, 2944, 9353),
                'p10': (372, 2305, 2901, 470, 2431, 7739),
            }[name]
            require(
                tuple(
                    result[k]
                    for k in (
                        'input_degree',
                        'determinant_degree',
                        'raw_degree',
                        'gcd_degree',
                        'primitive_degree',
                        'evaluated_primitive_bits',
                    )
                )
                == expected,
                'Exact specified adjugate degree failure',
            )
            require(result['primitive_degree'] > 4 * 24**2, 'Proposed degree cap fails')
        require(
            max(abs(x) for x in result['vector'])
            < 9 ** (result['n'] ** 2 + 1) * 2 ** (16 * result['n'] ** 2),
            'These degree failures are still paid vectors',
        )


def native_cycles():
    for multiplier, sign, seeds in ((3, -1, (1, 5, 17)), (5, 1, (1, 13, 17))):
        for seed in seeds:
            x, visited = seed, []
            while x not in visited and len(visited) < 100:
                visited.append(x)
                x = x // 2 if x % 2 == 0 else (multiplier * x + sign) // 2
            require(
                x == seed and min(visited) > 0, 'Native control cycle remains intact'
            )


def quotient_and_shift():
    n, width = 4, 9
    _, _, u = local_setup(n, 'zero')
    rows = int_rows(u, range(1, n + 1), range(width))
    augmented = [
        [rows[i][k] for i in range(n)] + [int(j == k) for j in range(width)]
        for k in range(width)
    ]
    hermite = flint.fmpz_mat(augmented).hnf()
    kernel = [[int(x) for x in row[n:]] for row in hermite.tolist() if not any(row[:n])]
    require(len(kernel) == n + 1, 'Saturated integral local kernel')
    exponent = u[n + 1]
    image = [
        [
            r[0],
            sum(
                r[k] * 8 ** u[n + 1 - k] * 9 ** (exponent - u[n + 1 - k])
                for k in range(width)
            ),
        ]
        for r in kernel
    ]
    image_hnf = [row for row in flint.fmpz_mat(image).hnf().tolist() if any(row)]
    require(
        image_hnf == [[729, 543584368530], [0, 4832597617785]],
        'Exact first-coordinate and tail image',
    )
    require(
        729 * 4832597617785 == 3**18 * 9093385 and 9093385 % 6 == 1,
        'The odd quotient index need not be two-three smooth',
    )
    _, _, u = local_setup(n, 'tm')
    small = flint.fmpz_mat(int_rows(u, range(-1, n + 1), range(7)))
    large = flint.fmpz_mat(int_rows(u, range(0, n + 1), range(8)))
    null, dimension = small.nullspace()
    require(
        dimension == 1 and large.ncols() - large.rank() == 3,
        'A new local generator enters the shifted filtration',
    )
    r = [int(null[k, 0]) for k in range(7)]
    require(
        flint.fmpz_mat([r + [0], [0] + r]).rank() == 2,
        'The generator and its shift do not span the next filtration level',
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    jobs = [
        (
            'small characteristic-two obstruction and integral repair',
            small_counterexample,
        ),
        ('integral tagged image ideals', lambda: sweep(args.quick)),
        (
            'forward recurrence, terminal failure and price inequalities',
            lambda: forward_checks(args.quick),
        ),
        (
            'finite reconstructed odd residual witnesses',
            lambda: residual_witnesses(args.quick),
        ),
        ('canonical actual-pair complete-price failure', canonical.check),
        (
            'Gaussian nondominance family',
            lambda: [
                gaussian.check(n) for n in ((25,) if args.quick else (25, 32, 40))
            ],
        ),
        (
            'adjugate identities, divisors and actual prices',
            lambda: adjugate_checks(args.quick),
        ),
        ('native signed and multiplier-five cycles', native_cycles),
        ('nonsmooth quotient and shifted generator entry', quotient_and_shift),
    ]
    for name, job in jobs:
        try:
            job()
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
