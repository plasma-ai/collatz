# evidence: full
"""Check the entire finite short-selector and sum-zero separation of L808.

Inputs are the public L803 literal sign word and assets/parameters.json.
Reconstruct the rational inverse modulo G; independently check its full
polynomial identity in bounded blocks; compute the complete two-parameter
congruence lattice and check the retained basis by membership and index.
Lift both basis vectors and verify every original integer kernel equation,
height and prime escape. Reconstruct the sum-zero constant image and one
generator, and verify the whole short-image formula. Actual jump/rank
certificates and the complete modified signed scan are freshly run.

Small dense and exhaustive controls exercise the general parameter map,
its integral congruences, and the failure of corrupted certificates.
--quick omits the large inverse and both height conclusions, explicitly.
No infinite source statement is tested, and no cached verdict is read.

Dependencies: exact Python integers, python-flint with one thread,
tools.Checker/evidence_parser, and the unchanged public L799 arithmetic
helper. No network, private input or file output. Expected full runtime
is a few minutes below 1 GiB; --quick takes a few seconds.

From the repository root:
uv run --no-sync python wiki/theory/g2_divergence/L808_short_sum_zero_image_separation/evidence/main.py
"""

from __future__ import annotations

import gc
import importlib.util
import itertools
import json
import math
import sys
import time
from collections.abc import Callable
from pathlib import Path
from types import ModuleType

from flint import ctx, fmpq_poly, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent
THEORY = HERE.parents[1]
LITERAL = THEORY / 'L803_actual_jump_height_separation/evidence/assets/window.json'
HELPER = THEORY / 'L799_minor_content_height_separation/evidence/util/arithmetic.py'
X = fmpz_poly([0, 1])


def require(condition: bool, message: str) -> None:
    """Keep every obligation active under python -O."""
    if not condition:
        raise ArithmeticError(message)


def rejects(operation: Callable[[], None]) -> bool:
    """Check a concrete failing input, without swallowing unrelated errors."""
    try:
        operation()
    except ArithmeticError:
        return True
    return False


def load_arithmetic() -> ModuleType:
    """Load the declared public helper by its stable path."""
    spec = importlib.util.spec_from_file_location('short_image_arithmetic', HELPER)
    if spec is None or spec.loader is None:
        raise ArithmeticError('public arithmetic helper unavailable')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def coeffs(poly: fmpz_poly) -> list[int]:
    """Read integer coefficients exactly."""
    return list(map(int, poly.coeffs()))


def height(poly: fmpz_poly) -> int:
    """Coefficient infinity norm, including the zero polynomial."""
    return max(map(abs, coeffs(poly)), default=0)


def reduce_shift(values: list[int], shift: int, g: list[int]) -> list[int]:
    """Sparse unit-leading reduction; no dense large-coefficient product."""
    e = len(g) - 1
    require(e > 0 and abs(g[-1]) == 1 and shift >= 0, 'remainder domain')
    work = [0] * shift + values + [0] * max(0, e - shift - len(values))
    terms = [(i, c) for i, c in enumerate(g[:-1]) if c]
    for j in range(len(work) - 1, e - 1, -1):
        scale = work[j] * g[-1]
        if scale:
            for i, c in terms:
                work[j - e + i] -= scale * c
        work[j] = 0
    return work[:e]


def product_remainder(
    left: list[int], right: list[int], g: list[int], arithmetic: ModuleType
) -> list[int]:
    """Reduce descending convolution blocks before retaining large coefficients."""
    e, degree = len(g) - 1, len(left) + len(right) - 2
    require(e > 0 and abs(g[-1]) == 1, 'streamed remainder domain')
    work = [0] * max(e, degree + 1)
    terms = [(i, c) for i, c in enumerate(g[:-1]) if c]
    stop = degree + 1
    while stop > 0:
        start = max(0, stop - 512)
        product = arithmetic.convolution_window(left, right, start, stop - 1, block=128)
        for j in range(stop - 1, start - 1, -1):
            value = work[j] + int(product[j])
            if j >= e:
                scale = value * g[-1]
                if scale:
                    for i, c in terms:
                        work[j - e + i] -= scale * c
                work[j] = 0
            else:
                work[j] = value
        del product
        stop = start
    return work[:e]


def parameter_lattice(
    u: list[int], v: list[int], d: int, delta: int
) -> tuple[int, int, int, int, int]:
    """Return tau,m,d0,k0,b0 for the complete congruence lattice."""
    require(d > 0 and delta != 0 and len(u) == len(v), 'parameter domain')
    require(math.gcd(d, *u) == 1, 'primitive common denominator')
    current, tau = d, 0
    for uj, vj in zip(u, v, strict=True):
        if current == 1:
            break
        divisor = math.gcd(current, uj)
        modulus = current // divisor
        t = pow(uj // divisor, -1, modulus) if modulus > 1 else 0
        s = (divisor - t * uj) // current
        require(s * current + t * uj == divisor, 'Bezout update identity')
        current, tau = divisor, (s * tau + t * vj) % d
    require(current == 1, 'complete Bezout functional')
    residual_gcd = d
    for uj, vj in zip(u, v, strict=True):
        residual_gcd = math.gcd(residual_gcd, (vj - tau * uj) % d)
        if residual_gcd == 1:
            break
    m = d // residual_gcd
    common = math.gcd(abs(delta), d)
    scale = common // math.gcd(common, tau * m)
    b0, d0 = m * scale, d // common
    require(tau * b0 % common == 0, 'scalar congruence divisibility')
    k0 = (tau * b0 // common) * pow(delta // common, -1, d0) % d0 if d0 > 1 else 0
    return tau, m, d0, k0, b0


def remainder(
    k: int, b: int, u: list[int], v: list[int], d: int, delta: int
) -> list[int]:
    """All congruences are checked before returning the integer remainder."""
    values = []
    for uj, vj in zip(u, v, strict=True):
        value, rest = divmod(-delta * k * uj + b * vj, d)
        require(rest == 0, 'every coordinate of the integral remainder')
        values.append(value)
    return values


def lift(k: int, values: list[int], g: fmpz_poly) -> fmpz_poly:
    """Choose the quotient constant that preserves the parameter k."""
    result = fmpz_poly(values) + (k - values[0]) * g
    require(result[0] == k, 'lifted constant coefficient')
    return result


def check_parameter_basis(
    parameters: list[list[int]], d0: int, k0: int, b0: int
) -> None:
    """Membership and exact index certify a basis of the entire lattice."""
    require(
        len(parameters) == 2 and all(len(row) == 2 for row in parameters),
        'two parameter vectors',
    )
    for k, b in parameters:
        require(
            b % b0 == 0 and (k - (b // b0) * k0) % d0 == 0,
            'parameter lattice membership',
        )
    determinant = (
        parameters[0][0] * parameters[1][1] - parameters[0][1] * parameters[1][0]
    )
    require(abs(determinant) == d0 * b0, 'full parameter-lattice index')


def kernel_check(q: fmpz_poly, a: list[int], r: int, arithmetic: ModuleType) -> None:
    """Check all original integer equations in bounded-memory blocks."""
    require(q.degree() <= 2 * r, 'original coefficient window')
    product = arithmetic.convolution_window(coeffs(q), a, 2 * r + 1, 3 * r, block=256)
    require(
        all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)),
        'every original integral kernel equation',
    )


def controls(checker: Checker, arithmetic: ModuleType) -> None:
    """Small exhaustive controls use direct matrix and polynomial arithmetic."""
    cases = [
        ([2, 3], [1, 4], 6, 2),
        ([3, 5], [7, -2], 15, -2),
        ([2, 3, 7], [3, -5, 4], 30, 4),
        ([1, 2], [3, 5], 1, 2),
    ]
    for u, v, d, delta in cases:
        tau, m, d0, k0, b0 = parameter_lattice(u, v, d, delta)
        for k, b in itertools.product(range(-2 * d, 2 * d + 1), repeat=2):
            actual = all(
                (-delta * k * uj + b * vj) % d == 0 for uj, vj in zip(u, v, strict=True)
            )
            scalar = (delta * k - tau * b) % d == 0 and b % m == 0
            basis = b % b0 == 0 and (k - (b // b0) * k0) % d0 == 0
            require(actual == scalar == basis, 'exhaustive complete parameter lattice')
    require(
        rejects(lambda: parameter_lattice([2, 4], [1, 2], 6, 2)),
        'nonprimitive denominator is rejected',
    )

    exhaustive_words = 0
    for r, patterns in [
        (2, [[1, 1, -1], [1, -1, -1]]),
        (3, [[1, 1, 1, -1], [-1, 1, 1, 1]]),
    ]:
        e, g = r + 1, 1 - X ** (r + 1)
        for pattern in patterns:
            a = [1] + [pattern[(j - 1) % e] for j in range(1, 3 * r + 1)]
            h = (g * fmpz_poly(a)).truncate(e + 1)
            divisor, inverse, _ = fmpq_poly(h).xgcd(fmpq_poly(g))
            require(divisor == 1 and h(1) != 0, 'small coprime domain')
            d = int(inverse.denom())
            u = reduce_shift(coeffs(inverse.numer()), 3 * r, coeffs(g))
            v = reduce_shift(u, 1, coeffs(g))
            require(
                fmpq_poly(u) / d == (fmpq_poly(X ** (3 * r)) * inverse) % fmpq_poly(g),
                'sparse reduction versus direct rational polynomial remainder',
            )
            require(
                product_remainder(u, coeffs(h), coeffs(g), arithmetic)
                == reduce_shift([d], 3 * r, coeffs(g)),
                'streamed whole inverse congruence',
            )
            delta = -2 * a[-1]
            a[-1] *= -1
            _, _, d0, k0, b0 = parameter_lattice(u, v, d, delta)
            q0 = lift(d0, remainder(d0, 0, u, v, d, delta), g)
            q1 = lift(k0, remainder(k0, b0, u, v, d, delta), g)
            rows = [[a[2 * r + 1 + i - k] for k in range(2 * r + 1)] for i in range(r)]
            basis = [q0, q1, *(g.left_shift(j) for j in range(1, r))]
            require(
                fmpz_mat([[int(q[j]) for j in range(2 * r + 1)] for q in basis]).rank()
                == r + 1,
                'small full kernel span',
            )
            for q in basis:
                direct = q * fmpz_poly(a)
                require(
                    all(direct[j] == 0 for j in range(2 * r + 1, 3 * r + 1)),
                    'small direct kernel equation',
                )
                kernel_check(q, a, r, arithmetic)
            for values in itertools.product((-1, 0, 1), repeat=2 * r + 1):
                exhaustive_words += 1
                q = fmpz_poly(list(values))
                actual = all(
                    sum(row[j] * values[j] for j in range(2 * r + 1)) == 0
                    for row in rows
                )
                k = values[0]
                b = int(h(1)) * sum(values) + delta * k
                integral = all(
                    (-delta * k * uj + b * vj) % d == 0
                    for uj, vj in zip(u, v, strict=True)
                )
                described = False
                if integral:
                    w = remainder(k, b, u, v, d, delta)
                    described = q % g == fmpz_poly(w)
                require(
                    actual == described, 'entire small cube versus quotient description'
                )
            bad = q0 + 1
            require(
                rejects(lambda bad=bad, a=a, r=r: kernel_check(bad, a, r, arithmetic)),
                'changed constant fails original equations',
            )
    require(exhaustive_words == 4860, 'complete declared small cube population')
    checker.check(
        'complete congruence, direct dense kernel, and 4860 cube controls', True
    )
    checker.check('nonprimitive and changed-vector failure controls', True)


def literal(
    checker: Checker, arithmetic: ModuleType
) -> tuple[list[int], list[int], fmpz_poly, fmpz_poly]:
    """Qualify the actual modified signs, not a chosen polynomial's degrees."""
    record = json.loads(LITERAL.read_text())
    r = 8191
    old = record['a'][: 3 * r + 1]
    channels = record['channels']
    require(
        record['base_r'] == r and record['defect_index'] == 3 * r + 1, 'base identity'
    )
    regenerated = [1] + [
        channels[(j - 1) % 16][((j - 1) // 16) % len(channels[(j - 1) % 16])]
        for j in range(1, 3 * r + 1)
    ]
    require(old == regenerated and set(old) == {-1, 1}, 'whole literal base prefix')
    a = old[:]
    a[-1] *= -1
    require(
        a[:-1] == old[:-1] and a[-1] - old[-1] == 2,
        'only the declared last symbol changes',
    )
    g = (1 - X**8144) * (1 + X**16 + X**32 + X**48)
    require(
        g.degree() == r + 1 and g[0] == 1 and g[g.degree()] == -1 and g(1) == 0,
        'recurrence end coefficients',
    )
    product = g * fmpz_poly(old)
    h = product.truncate(r + 2)
    require(
        all(product[j] == 0 for j in range(r + 2, 3 * r + 1)) and h(1) == 558,
        'entire original exact interval',
    )
    qualification = arithmetic.qualification(a, r, 23)
    require(
        qualification['jump_index'] == 16380
        and qualification['complexities'] == [8190, 8191]
        and qualification['window_ranks'] == [8191, 8192],
        'same actual jump and both ranks',
    )
    scan = qualification['scan']
    require(
        scan
        == {
            'maximum': {'bound': 14630, 'i': 8, 'k': 12, 'R': 11, 'sigma': -1},
            'maximal_runs': 150968519,
            'max_length': 47,
        },
        'entire modified signed scan',
    )
    require(
        243**250 > 2**1981 and scan['maximum']['bound'] < 25 * r,
        'strict signed-score enclosure',
    )
    c, rem = divmod(g, 1 - X)
    require(not rem and c(1) == 32576, 'integral divided generator and evaluation')
    cf = c * fmpz_poly(old)
    require(
        all(cf[j] == 558 for j in range(r + 1, 3 * r + 1)),
        'complete common divided-image interval',
    )
    checker.check(
        'literal changed prefix and entire principal recurrence interval', True
    )
    checker.check(
        'actual F23 jump, both ranks, and complete modified signed scan', True
    )
    checker.check('common image (558,32576) for every short shift', True)
    return old, a, g, h


def large(
    a: list[int], g: fmpz_poly, h: fmpz_poly, checker: Checker, arithmetic: ModuleType
) -> None:
    """Check all arithmetic behind the full-kernel and sum-zero claims."""
    started = time.monotonic()
    r, delta = 8191, 2
    witness = json.loads((HERE / 'assets/parameters.json').read_text())
    require(
        (witness['r'], witness['prime'], witness['flip_index'], witness['delta'])
        == (r, 23, 3 * r, delta),
        'parameter witness domain',
    )
    divisor, inverse, other = fmpq_poly(h).xgcd(fmpq_poly(g))
    require(divisor == 1, 'coprime numerator and recurrence')
    d, numerator = int(inverse.denom()), coeffs(inverse.numer())
    del inverse, divisor, other
    gc.collect()
    u = reduce_shift(numerator, 3 * r, coeffs(g))
    v = reduce_shift(u, 1, coeffs(g))
    del numerator
    require(
        math.gcd(d, *u) == 1 and d.bit_length() == 41024,
        'primitive inverse denominator',
    )
    reduced = product_remainder(u, coeffs(h), coeffs(g), arithmetic)
    target = reduce_shift([d], 3 * r, coeffs(g))
    require(
        reduced == target, 'full rational inverse congruence checked in integer blocks'
    )
    del reduced, target
    checker.check('fresh rational inverse with its complete integer congruence', True)
    _, m, d0, k0, b0 = parameter_lattice(u, v, d, delta)
    require(
        m == witness['m'] == 30 and d0 == d // 2 and b0 == 30, 'entire parameter index'
    )
    parameters = [[int(value) for value in row] for row in witness['parameter_basis']]
    check_parameter_basis(parameters, d0, k0, b0)
    require(
        (d0 * b0).bit_length() == witness['parameter_index_bits'] == 41028,
        'parameter index size',
    )
    for i, (k, b) in enumerate(parameters):
        require(
            b % b0 == 0 and (k - (b // b0) * k0) % d0 == 0,
            'retained pair belongs to full lattice',
        )
        q = lift(k, remainder(k, b, u, v, d, delta), g)
        kernel_check(q, a, r, arithmetic)
        observed = {'height_bits': height(q).bit_length(), 'sum_mod23': int(q(1)) % 23}
        require(
            observed
            == witness['vectors'][i]
            == {'height_bits': 20514, 'sum_mod23': [7, 21][i]},
            'whole lifted selector height and escape',
        )
        require(
            q.degree() <= r + 1 and height(q) < 2 ** (3 * r),
            'paid same-level degree and height',
        )
        require(558 * int(q(1)) == b - delta * k, 'exact sum functional')
        print(
            f'  direct selector {i}: height_bits={observed["height_bits"]}, sum_mod23={observed["sum_mod23"]}',
            flush=True,
        )
        del q
        gc.collect()
    checker.check(
        'complete integral parameter basis and both direct escaping lifts', True
    )

    tnum = [delta * (vj - uj) for uj, vj in zip(u, v, strict=True)]
    content = math.gcd(d, *tnum)
    big_d = d // content
    tnum = [value // content for value in tnum]
    require(math.gcd(big_d, *tnum) == 1, 'least common sum-zero denominator')
    require(
        big_d == int(witness['q0_minimum'])
        and big_d.bit_length() == 41016
        and big_d > 2 ** (5 * r),
        'exact all-family constant-coefficient obstruction',
    )
    qstar = lift(big_d, tnum, g)
    require(qstar(1) == 0 and qstar[0] == big_d, 'attained sum-zero constant image')
    kernel_check(qstar, a, r, arithmetic)
    require(height(qstar).bit_length() == 41016, 'explicit sum-zero lift size')
    require(
        g.gcd(g.derivative()).degree() == 0 and g(0) == 1 and (g // (1 - X))(1) != 0,
        'squarefree generator with simple root one',
    )
    checker.check(
        'whole sum-zero image, attained generator, and strict rate-five obstruction',
        True,
    )
    # The proof uses the inverse congruence and squarefreeness to identify
    # gcd(G,T)=1-X, avoiding a second expensive rational-gcd computation.
    require(
        rejects(lambda: remainder(d0 + 1, 0, u, v, d, delta)),
        'a changed parameter fails the actual congruences',
    )
    damaged = [[2 * value for value in parameters[0]], parameters[1]]
    require(
        rejects(lambda: check_parameter_basis(damaged, d0, k0, b0)),
        'doubling a basis row fails full index',
    )
    checker.check('changed-parameter and proper-sublattice failure controls', True)
    print(
        f'  full finite construction completed in {time.monotonic() - started:.1f} seconds',
        flush=True,
    )


def main() -> int:
    """Return a nonzero status on any failed mathematical obligation."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        arithmetic = load_arithmetic()
        controls(checker, arithmetic)
        _, a, g, h = literal(checker, arithmetic)
        if args.quick:
            print(
                'QUICK: large inverse and both height conclusions are omitted.',
                flush=True,
            )
        else:
            large(a, g, h, checker, arithmetic)
    except (
        ArithmeticError,
        ValueError,
        OSError,
        KeyError,
        TypeError,
        ZeroDivisionError,
    ) as error:
        checker.check('complete short-image separation certificate', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
