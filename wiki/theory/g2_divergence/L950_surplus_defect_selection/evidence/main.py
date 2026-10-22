# evidence: full
"""Check the finite inputs and constructions of L949 and L950.

Default: compare the complete quotient with 14094 small integer cube
vectors; check unit-leading variants, exact congruence intersection,
signed scans and corruptions; freshly reconstruct the literal L803
base qualification and rational inverse; certify the L808 seed plane
and both seed vectors; compute the whole three/four-parameter lattices
at h=1,2 and lift all their basis vectors; check direct selectors and
backward-shift repairs at the explicitly listed boundary controls.

The proof carries all h in 0..6552 using the fully checked base longest
run, the exact reciprocal formula and its uniform height estimate.
The boundary controls do not replace that argument. --quick omits all
large inverse, lattice and selector reconstruction and gives no literal
height verdict. No unbounded-source conclusion is computationally asserted.

Exact Python integers/rationals and python-flint, one thread. Public
inputs: the unchanged L803 window.json and L808 parameters.json. Runtime
imports: the unchanged L808 evidence/main.py arithmetic functions and
its L799 evidence/util/arithmetic.py dependency, plus tools.Checker and
evidence_parser. No private data, network or file output is used.
Expected full runtime: several minutes, below 2 GiB.

From the repository root:
uv run --no-sync python -O wiki/theory/g2_divergence/L950_surplus_defect_selection/evidence/main.py
"""

from __future__ import annotations

import gc
import importlib.util
import itertools
import json
import math
import resource
import sys
import time
from pathlib import Path
from types import ModuleType

from flint import ctx, fmpq_poly, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent
THEORY = HERE.parents[1]
X = fmpz_poly([0, 1])


def load(path: Path, name: str) -> ModuleType:
    """Load a declared public module by path, without executing its driver."""
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError('declared public arithmetic dependency unavailable')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


seed = load(THEORY / 'L808_short_sum_zero_image_separation/evidence/main.py', 'seed')
arithmetic = seed.load_arithmetic()
require = seed.require
coeffs = seed.coeffs


def trunc_div(numerator: fmpz_poly, g: fmpz_poly, h: int) -> fmpz_poly:
    """Integral formal division, including its final coefficient."""
    require(g[0] == 1 and h >= 0, 'integral formal division domain')
    terms = [(j, int(g[j])) for j in range(1, min(g.degree(), h) + 1) if g[j]]
    out = []
    for n in range(h + 1):
        out.append(int(numerator[n]) - sum(c * out[n - j] for j, c in terms if j <= n))
    return fmpz_poly(out)


def transfer(q: fmpz_poly, g: fmpz_poly, h: int, epsilon: int) -> fmpz_poly:
    """Correct the initial jet and pay every original coefficient."""
    return q + sparse_product(g, trunc_div(epsilon * int(q[0]) * X**h - q, g, h))


def sparse_product(g: fmpz_poly, q: fmpz_poly) -> fmpz_poly:
    """Multiply the sparse recurrence without dense coefficient swell."""
    result = fmpz_poly([])
    for j, c in enumerate(coeffs(g)):
        if c:
            result += c * q.left_shift(j)
    return result


def cross_tail(parameters: list[int], g: fmpz_poly, delta: int) -> fmpz_poly:
    """The entire cross polynomial, including its free last coefficient."""
    h = len(parameters) - 2
    a = fmpz_poly(parameters[:-1])
    return -delta * (g * a).truncate(h + 1) + parameters[-1] * X ** (h + 1)


def quotient_columns(u: list[int], g: fmpz_poly, delta: int, h: int) -> list[list[int]]:
    """All integer congruence rows; sparse remainders avoid a dense division."""
    g_values = coeffs(g)
    shifts = [seed.reduce_shift(u, j, g_values) for j in range(h + 2)]
    columns = []
    for j in range(h + 2):
        parameters = [int(i == j) for i in range(h + 2)]
        b = cross_tail(parameters, g, delta)
        terms = [(i, int(c)) for i, c in enumerate(b.coeffs()) if c]
        columns.append(
            [sum(c * shifts[i][k] for i, c in terms) for k in range(g.degree())]
        )
    e = g.degree()
    return [
        [column[j] if j < len(column) else 0 for column in columns] for j in range(e)
    ]


def bezout(a: int, b: int) -> tuple[int, int, int]:
    """Return the positive gcd and its exact integer Bezout coefficients."""
    old_r, r, old_s, s, old_t, t = a, b, 1, 0, 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    sign = 1 if old_r >= 0 else -1
    return sign * old_r, sign * old_s, sign * old_t


def congruence_basis(rows: list[list[int]], d: int) -> tuple[list[list[int]], int, int]:
    """Intersect every congruence; the row-basis transpose of L949's algorithm."""
    require(d > 0 and rows and rows[0], 'congruence lattice domain')
    n = len(rows[0])
    basis = [[int(i == j) for j in range(n)] for i in range(n)]
    index, updates = 1, 0
    for row in rows:
        c = [
            sum(b * a for b, a in zip(vector, row, strict=True)) % d for vector in basis
        ]
        if not any(c):
            continue
        for j in range(1, n):
            if not c[j]:
                continue
            a, b = c[0], c[j]
            s, u, v = bezout(a, b)
            old0, oldj = basis[0], basis[j]
            basis[0] = [u * x + v * y for x, y in zip(old0, oldj, strict=True)]
            basis[j] = [
                (-b // s) * x + (a // s) * y for x, y in zip(old0, oldj, strict=True)
            ]
            c[0], c[j] = s, 0
        factor = d // math.gcd(d, c[0])
        basis[0] = [factor * value for value in basis[0]]
        basis = [list(map(int, vector)) for vector in fmpz_mat(basis).hnf().tolist()]
        index *= factor
        updates += 1
    require(abs(int(fmpz_mat(basis).det())) == index, 'exact congruence index')
    require(
        all(
            sum(x * y for x, y in zip(vector, row, strict=True)) % d == 0
            for row in rows
            for vector in basis
        ),
        'complete basis membership',
    )
    return basis, index, updates


def reconstructed(
    parameters: list[int], columns: list[list[int]], d: int, g: fmpz_poly
) -> fmpz_poly:
    """Reject nonintegral parameters, then construct the complete section."""
    values = []
    for row in columns:
        q, rem = divmod(sum(x * y for x, y in zip(parameters, row, strict=True)), d)
        require(rem == 0, 'every quotient integrality congruence')
        values.append(q)
    w = fmpz_poly(values)
    a = fmpz_poly(parameters[:-1])
    return w + sparse_product(g, trunc_div(a - w, g, len(parameters) - 2))


def backward(q: fmpz_poly, g: fmpz_poly, t: int) -> fmpz_poly:
    """An integral representative of X^(-t) times the seed class."""
    if not t:
        return q
    numerator = q - sparse_product(g, trunc_div(q, g, t - 1))
    require(numerator.truncate(t) == 0, 'exact backward divisibility')
    return numerator.right_shift(t)


def full_span_member(
    q: fmpz_poly, k: int, b: int, g: fmpz_poly, h: int, t: int, delta: int
) -> tuple[fmpz_poly, fmpz_poly]:
    """Pay one of the extra quotient directions in the full rational span."""
    require(
        0 <= t <= h and b % delta == 0 and 2 * k % delta == 0,
        'backward repair domain and integral cross tail',
    )
    v = backward(q, g, t)
    tail = fmpz_poly([-2 * k, b]).left_shift(h - t)
    a = trunc_div(tail, g, h)
    require(all(int(c) % delta == 0 for c in a.coeffs()), 'whole integral initial jet')
    a = fmpz_poly([-int(c) // delta for c in a.coeffs()])
    result = v + sparse_product(g, trunc_div(a - v, g, h))
    require(result.truncate(h + 1) == a, 'whole repaired initial jet')
    return result, tail


def small() -> None:
    """Complete tiny cubes test necessity and sufficiency, not just generators."""
    count = 0
    for r, patterns in [
        (2, [[1, 1, -1], [1, -1, -1]]),
        (3, [[1, 1, 1, -1], [-1, 1, 1, 1]]),
    ]:
        e, g = r + 1, 1 - X ** (r + 1)
        for pattern in patterns:
            old = [1] + [pattern[(j - 1) % e] for j in range(1, 3 * r + 1)]
            jpoly = (g * fmpz_poly(old)).truncate(e + 1)
            gcd, inverse, _ = fmpq_poly(jpoly).xgcd(fmpq_poly(g))
            require(gcd == 1 and jpoly(1) != 0, 'small coprime domain')
            d, numerator = int(inverse.denom()), coeffs(inverse.numer())
            ref = None
            for h in range(r):
                n = 3 * r - h
                a, delta = old[:], -2 * old[n]
                a[n] *= -1
                u = seed.reduce_shift(numerator, n, coeffs(g))
                rows = quotient_columns(u, g, delta, h)
                basis, _, _ = congruence_basis(rows, d)
                lifts = [reconstructed(p, rows, d, g) for p in basis]
                full = lifts + [g.left_shift(j) for j in range(h + 1, r)]
                require(
                    fmpz_mat(
                        [[int(q[j]) for j in range(2 * r + 1)] for q in full]
                    ).rank()
                    == r + 1,
                    'complete quotient rational rank',
                )
                for parameters, q in zip(basis, lifts, strict=True):
                    product = q * fmpz_poly(a)
                    require(
                        q.degree() <= 2 * r
                        and all(product[t] == 0 for t in range(2 * r + 1, 3 * r + 1)),
                        'small direct kernel equations',
                    )
                    require(
                        q.truncate(h + 1) == fmpz_poly(parameters[:-1]),
                        'entire initial jet',
                    )
                    require(
                        jpoly(1) * q(1) == cross_tail(parameters, g, delta)(1),
                        'sum character',
                    )
                if h == 0:
                    ref = lifts[0]
                    delta0 = delta
                shifted = transfer(ref, g, h, delta0 // delta)
                product = shifted * fmpz_poly(a)
                require(
                    all(product[t] == 0 for t in range(2 * r + 1, 3 * r + 1))
                    and shifted(1) == ref(1),
                    'small triangular transfer',
                )
                matrix = [
                    [a[2 * r + 1 + i - k] for k in range(2 * r + 1)] for i in range(r)
                ]
                for values in itertools.product((-1, 0, 1), repeat=2 * r + 1):
                    count += 1
                    q = fmpz_poly(list(values))
                    actual = all(
                        sum(c * x for c, x in zip(row, values, strict=True)) == 0
                        for row in matrix
                    )
                    initial = list(values[: h + 1])
                    b = int(
                        jpoly(1) * q(1)
                        + delta * (g * fmpz_poly(initial)).truncate(h + 1)(1)
                    )
                    params = [*initial, b]
                    nums = [
                        sum(c * x for c, x in zip(row, params, strict=True))
                        for row in rows
                    ]
                    described = all(v % d == 0 for v in nums) and q % g == fmpz_poly(
                        [v // d for v in nums]
                    )
                    require(actual == described, 'entire cube versus complete quotient')
    require(count == 14094, 'complete small cube coverage')
    print('small complete quotient and transfer: 14094 cube vectors', flush=True)

    # Exercise a positive unit leading coefficient, nonsign integer F0,
    # and integral transfer ratios other than one or minus one.
    r, g = 2, (1 - X) ** 2 * (1 + X)
    old = trunc_div(fmpz_poly([1]), g, 3 * r)
    u0 = seed.reduce_shift([1], 3 * r, coeffs(g))
    rows0 = quotient_columns(u0, g, 6, 0)
    q = reconstructed([1, 0], rows0, 1, g)
    for h, delta in itertools.product(range(r), (3, -2)):
        qh = transfer(q, g, h, 6 // delta)
        product = qh * (old + delta * X ** (3 * r - h))
        require(
            all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)) and qh(1) == q(1),
            'positive-leading and nonunit-ratio transfer',
        )
        reciprocal_weight = sum(map(abs, coeffs(trunc_div(fmpz_poly([1]), g, h))))
        require(
            seed.height(qh)
            <= seed.height(q)
            * (1 + sum(map(abs, coeffs(g))) * (abs(6 // delta) + reciprocal_weight)),
            'entire general transfer height',
        )


def score_controls() -> None:
    """Compare bitset scanning with every literal comparison on all six-letter words."""
    for letters in itertools.product((-1, 1), repeat=6):
        a = [1, *letters]
        best, longest, runs = -(10**6), 0, 0
        for lag in range(1, 6):
            for sigma in (-1, 1):
                for start in range(1, 7 - lag):
                    length = 0
                    while (
                        start + lag + length <= 6
                        and a[start + length] == sigma * a[start + lag + length]
                    ):
                        length += 1
                        best = max(best, 1750 * length - 231 * (start + lag))
                    longest = max(longest, length)
                    if length and (
                        start == 1 or a[start - 1] != sigma * a[start + lag - 1]
                    ):
                        runs += 1
        observed = arithmetic.signed_scan(a, 2)
        require(
            (
                observed['maximum']['bound'],
                observed['max_length'],
                observed['maximal_runs'],
            )
            == (best, longest, runs),
            'complete signed scan versus direct comparisons',
        )


def failure_controls() -> None:
    """Reject nonintegral parameters and a proper sublattice certificate."""
    rows, d = [[1, 2, 3], [3, 1, 4]], 6
    basis, index, _ = congruence_basis(rows, d)
    require(
        seed.rejects(lambda: reconstructed([1, 0, 0], rows, d, 1 - X**2)),
        'nonintegral parameter is rejected',
    )
    damaged = [basis[0], basis[1], [2 * v for v in basis[2]]]
    require(
        seed.rejects(
            lambda: require(
                abs(int(fmpz_mat(damaged).det())) == index, 'complete lattice index'
            )
        ),
        'proper sublattice is rejected',
    )


def large(checker: Checker) -> None:
    """Fresh literal reconstruction; uniform claims use the proved reductions."""
    started = time.monotonic()
    r = 8191
    record = json.loads(seed.LITERAL.read_text())
    old = record['a'][: 3 * r + 1]
    channels = record['channels']
    require(
        record['base_r'] == r
        and record['prime'] == 23
        and record['defect_index'] == 3 * r + 1,
        'literal input identity',
    )
    require(
        len(channels) == 16
        and [len(c) for c in channels] == [509] * 15 + [4]
        and channels[-1] == [1, 1, 1, -1],
        'literal channel domain',
    )
    regenerated = [1] + [
        channels[(j - 1) % 16][((j - 1) // 16) % len(channels[(j - 1) % 16])]
        for j in range(1, 3 * r + 1)
    ]
    require(old == regenerated and set(old) == {-1, 1}, 'whole literal base word')
    qualification = arithmetic.qualification(old, r, 23)
    require(
        qualification == record['base_qualification'], 'fresh full base qualification'
    )
    require(qualification['scan']['max_length'] == 47, 'whole longest signed run')
    require(
        qualification['jump_index'] == 16380
        and qualification['complexities'] == [8190, 8191]
        and qualification['window_ranks'] == [8191, 8192],
        'same-prime actual jump and ranks',
    )
    require(
        qualification['scan']['maximum']
        == {'bound': 14630, 'i': 8, 'k': 12, 'R': 11, 'sigma': -1},
        'base attained rational score',
    )
    g = (1 - X**8144) * (1 + X**16 + X**32 + X**48)
    gf = g * fmpz_poly(old)
    jpoly = gf.truncate(r + 2)
    require(
        all(gf[j] == 0 for j in range(r + 2, 3 * r + 1)) and jpoly(1) == 558,
        'entire base recurrence',
    )
    print('literal qualification complete', flush=True)
    require(
        3 * r - 6552 == 18021 and 2 * r + 1 < 18021,
        'unchanged jump and first-failure range',
    )
    require(
        3 * 47 + 2 == 143 and 1750 * 143 - 231 * (18021 - 142) == -3879799,
        'uniform modified-run bound',
    )
    require(
        5 * (2 * r - 6552 - 1) >= 6 * r - 5 and 25 * r > 14630 and 243**250 > 2**1981,
        'uniform surplus and strict low score',
    )
    for h in (1, 2, 6552):
        a = old[:]
        a[3 * r - h] *= -1
        scan = arithmetic.signed_scan(a, r)
        require(
            scan['maximum'] == qualification['scan']['maximum']
            and scan['max_length'] <= 143,
            'whole changed-window scan control',
        )
    checker.check(
        'literal actual jump, whole signed domains, and uniform qualification bounds',
        True,
    )
    gcd, inverse, other = fmpq_poly(jpoly).xgcd(fmpq_poly(g))
    require(gcd == 1, 'coprime base numerator')
    d, numerator = int(inverse.denom()), coeffs(inverse.numer())
    del inverse, other, gcd
    gc.collect()
    u0 = seed.reduce_shift(numerator, 3 * r, coeffs(g))
    v = seed.reduce_shift(u0, 1, coeffs(g))
    require(
        seed.product_remainder(u0, coeffs(jpoly), coeffs(g), arithmetic)
        == seed.reduce_shift([d], 3 * r, coeffs(g)),
        'whole inverse congruence',
    )
    witness = json.loads(
        (
            THEORY
            / 'L808_short_sum_zero_image_separation/evidence/assets/parameters.json'
        ).read_text()
    )
    params = [[int(v) for v in row] for row in witness['parameter_basis']]
    _, _, d0, k0, b0 = seed.parameter_lattice(u0, v, d, 2)
    seed.check_parameter_basis(params, d0, k0, b0)
    require(
        d.bit_length() == 41024 and math.gcd(d, *u0) == 1,
        'primitive common inverse denominator',
    )
    require(
        (witness['r'], witness['prime'], witness['flip_index'], witness['delta'])
        == (r, 23, 3 * r, 2),
        'seed parameter witness domain',
    )
    require(
        all(b % 2 == 0 and abs(b) < 2**20516 and abs(k) < 2**20514 for k, b in params),
        'all paid seed parameter bounds',
    )
    print('inverse and full seed plane checked', flush=True)
    checker.check('fresh inverse, complete seed plane and whole parameter bounds', True)
    for h in (1, 2):
        u = seed.reduce_shift(numerator, 3 * r - h, coeffs(g))
        rows = quotient_columns(u, g, -2 * old[3 * r - h], h)
        basis, index, updates = congruence_basis(rows, d)
        a = old[:]
        a[3 * r - h] *= -1
        for parameters in basis:
            q = reconstructed(parameters, rows, d, g)
            seed.kernel_check(q, a, r, arithmetic)
            require(
                q.truncate(h + 1) == fmpz_poly(parameters[:-1])
                and 558 * q(1) == cross_tail(parameters, g, -2 * old[3 * r - h])(1),
                'complete literal basis lift and character',
            )
            del q
        print(
            f'h={h} full lattice: index_bits={index.bit_length()}, updates={updates}, parameter_bits={max(abs(v).bit_length() for row in basis for v in row)}',
            flush=True,
        )
        del rows, basis, u
        gc.collect()
    checker.check('entire h=1 and h=2 parameter lattices and all basis lifts', True)
    for i, (k, b) in enumerate(params):
        q = seed.lift(k, seed.remainder(k, b, u0, v, d, 2), g)
        a0 = old[:]
        a0[-1] *= -1
        seed.kernel_check(q, a0, r, arithmetic)
        require(
            seed.height(q).bit_length() == 20514 and int(q(1)) % 23 == [7, 21][i],
            'seed full height and sum',
        )
        for h in (0, 1, 2, 15, 16, 63, 64, 6552):
            delta = -2 * old[3 * r - h]
            qh = transfer(q, g, h, 2 // delta)
            a = old[:]
            a[3 * r - h] *= -1
            seed.kernel_check(qh, a, r, arithmetic)
            initial = qh.truncate(h + 1)
            require(
                initial == (2 // delta) * k * X**h and qh(1) == q(1),
                'full transfer jet and character',
            )
            require(
                qh.degree() <= 2 * r and seed.height(qh) ** 2 <= 2 ** (9 * r),
                'original height budget',
            )
            # The two remainders agree because their difference is the
            # displayed integral G correction; check it by exact division
            # by the short correction, not a dense huge-coefficient remainder.
            correction = trunc_div((2 // delta) * k * X**h - q, g, h)
            require(
                qh - q == sparse_product(g, correction), 'entire same-class identity'
            )
            print(
                f'seed={i} h={h} delta={delta} degree={qh.degree()} height_bits={seed.height(qh).bit_length()} sum_mod23={int(qh(1)) % 23}',
                flush=True,
            )
            del qh
        for h, t in ((1, 1), (2, 1), (2, 2), (6552, 1), (6552, 3276), (6552, 6552)):
            delta = -2 * old[3 * r - h]
            qh, tail = full_span_member(q, k, b, g, h, t, delta)
            a = old[:]
            a[3 * r - h] *= -1
            seed.kernel_check(qh, a, r, arithmetic)
            require(
                558 * qh(1) == tail(1) and qh(1) == q(1), 'whole backward sum character'
            )
            require(
                seed.height(qh) < 2**20536 and seed.height(qh) ** 2 <= 2 ** (9 * r),
                'whole backward reconstruction budget',
            )
            print(
                f'backward seed={i} h={h} t={t} degree={qh.degree()} height_bits={seed.height(qh).bit_length()}',
                flush=True,
            )
            del qh
        require(
            seed.rejects(
                lambda q=q, a0=a0: seed.kernel_check(q + 1, a0, r, arithmetic)
            ),
            'a corrupted seed fails original kernel equations',
        )
        del q
        gc.collect()
    inverse_short = trunc_div(fmpz_poly([1]), g, 6552)
    explicit = fmpz_poly([int(j % 64 == 0) - int(j % 64 == 16) for j in range(6553)])
    require(
        inverse_short == explicit and (g * explicit).truncate(6553) == 1,
        'whole truncated reciprocal, all coefficients and endpoints',
    )
    require(
        g * (1 - X**16) == (1 - X**8144) * (1 - X**64),
        'exact reciprocal rational identity',
    )
    require(
        sum(abs(int(c)) for c in inverse_short.coeffs()) == 206,
        'full reciprocal weight',
    )
    require(
        1657 == 1 + 8 * (1 + 206)
        and 1657 < 2**11
        and 3 * r > 20525
        and 9 * r > 2 * 20525,
        'uniform exact direct budget',
    )
    require(
        3737665 == 1649 + 8 * 206 * (1649 + 618)
        and 3737665 < 2**22
        and 3 * r > 20536
        and 9 * r > 2 * 20536,
        'uniform exact full-span budget',
    )
    checker.check(
        'both seed selectors and all 28 literal reconstruction controls', True
    )
    checker.check(
        'exact reciprocal and total height bounds for every h in 0..6552', True
    )
    print(
        f'large seconds={time.monotonic() - started:.2f} maxrss={resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}',
        flush=True,
    )


def main() -> int:
    """Default to the full check and reject failures even under Python -O."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        small()
        score_controls()
        failure_controls()
        checker.check(
            'complete small cubes, unit-leading variants, signed scans and failures',
            True,
        )
        if args.quick:
            print(
                'QUICK: large inverse, quotient lattices and all literal height conclusions omitted.',
                flush=True,
            )
        else:
            large(checker)
    except (
        ArithmeticError,
        ValueError,
        OSError,
        KeyError,
        TypeError,
        ZeroDivisionError,
    ) as error:
        checker.check('complete surplus-defect quotient certificate', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
