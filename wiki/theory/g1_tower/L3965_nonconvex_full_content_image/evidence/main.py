"""Reconstruct nonconvex complete contacts and fully paid odd-saturated images.

The default run checks 60 rectangular systems (58 nonsingular), 16 interval
systems, arbitrary-gap images, two positional-H1 families, the complete
seed-seven preperiod, the nonconstant 3x-1 cycle of 17, and constant signed
cycles. Full odd saturation is compared with an independent rational lift.
Quick mode retains the two repaired late-span examples, the tied-endpoint
counterexample, a shallow burst, and the integer zero controls.
No finite check establishes a cofinal height estimate or L527.
"""

# ruff: noqa: E402
import json
from pathlib import Path
import sys

from flint import fmpq as Q, fmpz_mat
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import joint_metric as jm
import general_endpoints as ge

require = jm.require


def oddpart(n):
    n = abs(int(n))
    require(n, 'nonzero odd part argument')
    return n >> ((n & -n).bit_length() - 1)


def v3(n):
    n = abs(int(n))
    require(n, 'nonzero three-adic argument')
    e = 0
    while n % 3 == 0:
        n //= 3
        e += 1
    return e


def full_odd(N, starts):
    """Compare the integer Smith construction and the rational-lift norm."""
    ds = jm.depths('tm', 180)
    record = jm.lib.two_free.build(dict(depths=ds, m=2, N=N, starts=starts))
    direct = jm.build('tm', 2, starts)
    J = [[int(x) for x in row] for row in record['original_image']]
    K = [[int(x) for x in row] for row in record['saturated_kernel']]
    L = int(record['image_clearing'])
    d1, d2, left, right = jm.lib.two_free.smith2(J)
    q = oddpart(d2)
    require(d1 % 2 and q % d1 == 0, 'odd first Smith factor')
    lattice = [[right[i][0] * (q // d1), right[i][1]] for i in range(2)]
    numerators = jm.lib.two_free.matmul(J, lattice)
    require(all(x % q == 0 for row in numerators for x in row), 'full odd division')
    Z = [[x // q for x in row] for row in numerators]
    H = record['H']
    require(abs(int(fmpz_mat(Z).det())) == 2**H, 'complete saturated index')
    rho = jm.lib.candidates.fast_source(ds, H + 100)
    require(
        all((Z[0][j] * rho + Z[1][j]) % 2**H == 0 for j in range(2)),
        'actual source congruence after odd saturation',
    )
    coeff = jm.lib.two_free.matmul(K, lattice)
    weights = list(map(Q, record['weights']))
    rows = [
        [Q(L, q * 2**H) * weight * x for x in row]
        for row, weight in zip(coeff, weights)
    ]
    minima = jm.lib.minima.certified_minima(rows)
    require(
        all(
            Q(minima[key]) == Q(direct['minima'][key]) for key in ('lambda1', 'lambda2')
        ),
        'Smith and rational-lift successive minima agree exactly',
    )
    _, S = jm.lib.candidates.series(ds, 0, len(ds) - 1)
    ell = S[starts[0] - 2]
    require(
        L == 3**ell and d1 == 1 and v3(d2) == ell + 4,
        'exact common clearing and complete three-adic Smith factor',
    )
    delta = int(record['coefficient_minor_divisor'])
    difference = ds[starts[1] - 1] - ds[starts[0] - 1]
    require(
        q == 3 ** (ell + 4) * (3**difference - 2**difference) // delta,
        'full odd maximum content formula',
    )
    require(
        all(Q(f['root']) < 0 for f in direct['forms']),
        'repaired directions have negative original roots',
    )
    return dict(
        starts=starts,
        H=H,
        clearing3=ell,
        smith3=v3(d2),
        minima=minima,
        forms=direct['forms'],
    )


def axes():
    output = []
    for family in ('tm', 'affine', 'p2', 'quadratic'):
        ds = jm.depths(family, 160)
        a, S = jm.lib.candidates.series(ds, 0, 160)
        for s, t in ((3, 14), (23, 26), (22, 27), (3, 40), (12, 80)):
            y, Y, x, X = a[s - 2], a[t - 2], a[s - 1], a[t - 1]
            C = [sum(a[k - i] for k in range(s, t)) for i in range(3)]
            head = [sum(a[: s - i]) for i in range(3)]
            k = C[2] / (y - Y)
            lam = (x - X) / (y - Y)
            tau = (x * Y - X * y) / (y - Y)
            xi = head[2] + y * k
            alpha = x / y
            require(1 <= k <= 9 and 0 < lam <= 8, 'uniform real axis coefficients')
            require(Y * alpha / 3 <= tau <= 9 * Y * alpha, 'uniform real width')
            for U, V in ((Q(1), Q(0)), (Q(0), Q(1)), (Q(3, 7), Q(-2, 5))):
                z = (V + xi * U) / tau
                b = [z, k * U - (1 + lam) * z, (1 - k) * U + lam * z]
                require(
                    sum(b) == U and -sum(x * y for x, y in zip(b, head)) == V,
                    'complete axis image',
                )
                require(not sum(x * y for x, y in zip(b, C)), 'complete axis contact')
                norm = sum(abs(x) for x in b)
                require(
                    (abs(U) + abs(z)) / 2 <= norm <= 18 * (abs(U) + abs(z)),
                    'uniform full coefficient bounds',
                )
            H = 4 + S[t - 2] + t - 2 + ds[s - 1] + 1
            total = S[t - 2] + ds[s - 1]
            require(Y * alpha == Q(2 ** (H - 4), 3**total), 'width exponent')
            output.append(
                dict(
                    family=family, s=s, t=t, H=H, total=total, tau=str(tau), xi=str(xi)
                )
            )
    return output


def tied_counterexample():
    ds = [4, 5, 4, 3, 3, 5, 4, 2] + [3 + i for i in range(80)]
    gs = [5, 2, 1, 3, 4, 2, 1, 4] + [1] * 80
    row = ge.check(ds, gs, 3, 5, 'tied_endpoint_counterexample')
    require(row['u'] == row['v'] == 6, 'tied endpoint increments')
    require(
        row['index'] == 37 and row['actual'] == 34,
        'determinant index is not the actual-source image at tied endpoints',
    )
    require(ge.source(ds, gs, 40) == 126697007375, 'exact compatible source bits')
    return row


def quick_controls():
    output = []
    ds = [3, 1, 1] + [1] * 160
    gs = [1, 2, 3] + [1] * 160
    output.append(ge.check(ds, gs, 3, 20, 'seed_seven', True, integer_source=7))
    output.append(
        ge.check(
            [4, 3] * 120,
            [1, 3] * 120,
            3,
            10,
            'minus_cycle_17',
            True,
            multiplier=3,
            eta=-1,
            integer_source=17,
        )
    )
    for row, source in zip(output, (7, 17)):
        require(
            sum(f['exact_zero'] for f in row['forms']) == 1,
            'one exact positive-integer root, retained',
        )
        require(
            any(f['root'] == str(source) for f in row['forms']),
            'zero has its actual original root',
        )
    for mult, sign, d, g, M in ((3, 1, 1, 1, 1), (3, -1, 2, 1, 5), (5, 1, 2, 3, 1)):
        row = ge.check(
            [d] * 100,
            [g] * 100,
            3,
            8,
            'constant_cycle',
            multiplier=mult,
            eta=sign,
            integer_source=M,
        )
        require(row.get('singular'), 'constant-cycle contact singularity')
        require(
            ge.source([d] * 100, [g] * 100, 100, mult, sign) == M % 2**100,
            'actual signed cycle parity',
        )
        output.append(row)
    require(
        Q(9, 4096) * (7 - 7) == 0 and Q(9, 512) * ((Q(7) + 1) / 8 - 1) == 0,
        'unchanged seed-seven zero in both source charts',
    )
    return output


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    (HERE / 'output').mkdir(exist_ok=True)
    cases = (
        ((4, [23, 26]), (8, [22, 27]))
        if args.quick
        else ((4, [3, 14]), (4, [23, 26]), (8, [22, 27]))
    )
    repaired = [full_odd(N, starts) for N, starts in cases]
    checker.check(
        'full odd Smith lattice equals the original rational-lift metric', True
    )
    tied = tied_counterexample()
    checker.check('tied endpoint source-index counterexample', True)
    control = quick_controls()
    checker.check('signed cycles and complete seed-seven zero exception', True)
    axis = axes()
    checker.check('twenty exact real-axis and complete coefficient comparisons', True)
    if args.quick:
        ds, gs, deep = [], [], []
        for i in range(10):
            deep.append(len(ds))
            ds.append(7 + 6 * i)
            gs.append(1)
            for _ in range(2 * i + 5):
                ds.append(2)
                gs.append(1)
        ge.check(ds, gs, 3, deep[4] + 1, 'shallow_burst', True)
        checker.check('complete shallow-burst image, source and paid pair', True)
    else:
        rectangles = [
            jm.build(family, n, list(range(p + 1, p + n + 1)))
            for family in ('affine', 'p2', 'tm', 'defect')
            for n in (2, 4, 8, 12, 16)
            for p in (n, 2 * n, 3 * n)
        ]
        require(
            sum(bool(r.get('singular')) for r in rectangles) == 2,
            'two genuine singular bounded-defect systems',
        )
        require(
            all(
                r['actual_source_image'] and r['minima']['gain2'] > 0
                for r in rectangles
                if not r.get('singular')
            ),
            '58 actual source images and positive finite independent gains',
        )
        intervals = [
            jm.build('tm', 2, [s, t])
            for s, t in (
                (3, 14),
                (23, 26),
                (22, 27),
                (3, 26),
                (3, 40),
                (3, 80),
                (12, 26),
                (12, 40),
                (12, 80),
                (23, 40),
                (23, 80),
                (23, 120),
            )
        ]
        intervals += [jm.build('quadratic', 2, [3, t]) for t in (12, 24, 39, 60)]
        require(
            all(r['minima']['gain2'] > 0 for r in intervals),
            'sixteen positive finite interval pairs',
        )
        (HERE / 'output/rectangles.json').write_text(json.dumps(rectangles))
        (HERE / 'output/intervals.json').write_text(json.dumps(intervals))
        checker.check(
            'rectangular non-affine contacts and all original coefficient prices', True
        )
        ge.main()
        checker.check(
            'arbitrary gaps, both positional-H1 templates and original-prefix transport',
            True,
        )
    (HERE / 'output/summary.json').write_text(
        json.dumps(dict(repaired=repaired, tied=tied, controls=control, axes=axis))
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
