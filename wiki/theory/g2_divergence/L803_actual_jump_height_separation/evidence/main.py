# evidence: full
"""Check a qualifying all-witness obstruction and its first-failure escape.

The literal signs are in assets/window.json. At r=8191 the default run
reconstructs a primitive rank-one quotient from rational polynomial xgcd,
checks every integer kernel identity, and proves an all-witness lower
bound above 2^(5r). At r=12287 it checks the first recurrence failure,
the actual jump, triangular rank certificate, and an integral escape of
height 385. Both complete signed scans and the first window's independent
finite-field rank certificates are freshly evaluated.

Small controls compare polynomial reductions and rank certificates with
direct matrices. The general first-failure formula is checked for both
index parities, nonunit integer diagonals, nonmonic recurrences, and the
weight-16 endpoint. Corruptions must fail. These are author checks, not
independent verification or an asymptotic selection theorem.

Arithmetic: exact integers, rationals and prime fields, one FLINT thread.
The unchanged L799 arithmetic helper supplies polynomial rank certificates,
complete signed scans and bounded-memory integer convolution. There is no
private input, cached verdict, source theorem, network use or file output.
Expected full runtime: about two minutes below 2 GiB. --quick omits the
large inverse and therefore the all-witness height conclusion, but checks
the literal qualifications and entire later first-failure construction.

From the repository root:
uv run --no-sync python wiki/theory/g2_divergence/L803_actual_jump_height_separation/evidence/main.py
"""

from __future__ import annotations

import gc
import importlib.util
import json
import math
import sys
import time
from collections.abc import Callable
from pathlib import Path
from types import ModuleType
from typing import Any

from flint import ctx, fmpq_poly, fmpz_mat, fmpz_poly, nmod_mat

from tools import Checker, evidence_parser

ctx.threads = 1
# The retained exact coefficient has about 12,350 decimal digits.
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent
HELPER = (
    HERE.parents[1] / 'L799_minor_content_height_separation/evidence/util/arithmetic.py'
)


def require(condition: bool, message: str) -> None:
    """Keep every mathematical obligation active under python -O."""
    if not condition:
        raise ArithmeticError(message)


def load_helper() -> ModuleType:
    """Load the explicitly declared public dependency by path."""
    spec = importlib.util.spec_from_file_location('exact_window_arithmetic', HELPER)
    if spec is None or spec.loader is None:
        raise ArithmeticError('unavailable arithmetic helper')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rejects(operation: Callable[[], None]) -> bool:
    """A corrupted certificate must fail its actual mathematical obligation."""
    try:
        operation()
    except ArithmeticError:
        return True
    return False


def coefficients(poly: fmpz_poly) -> list[int]:
    """Return an exact integer coefficient vector."""
    return list(map(int, poly.coeffs()))


def reduce_shift(values: list[int], shift: int, g: list[int]) -> list[int]:
    """Integral monic division using the sparse defining relation."""
    e = len(g) - 1
    require(e > 0 and abs(g[-1]) == 1 and shift >= 0, 'monic division domain')
    work = [0] * shift + values + [0] * max(0, e - shift - len(values))
    terms = [(i, c) for i, c in enumerate(g[:-1]) if c]
    for k in range(len(work) - 1, e - 1, -1):
        scale = work[k] * g[-1]
        if scale:
            for i, c in terms:
                work[k - e + i] -= scale * c
        work[k] = 0
    return work[:e]


def remainder_row(g: list[int], selected: int, degree: int) -> list[int]:
    """One complete row of reduction modulo G, through the given degree."""
    e = len(g) - 1
    require(abs(g[-1]) == 1 and 0 <= selected < e, 'remainder row domain')
    row = [int(j == selected) for j in range(e)]
    terms = [(i, c) for i, c in enumerate(g[:-1]) if c]
    for k in range(e, degree + 1):
        row.append(-g[-1] * sum(c * row[k - e + i] for i, c in terms))
    return row[: degree + 1]


def direct_complexity(values: list[int], prime: int) -> int:
    """Small independent recurrence consistency tests, with no update rule."""
    if not any(value % prime for value in values):
        return 0
    for degree in range(1, len(values)):
        rows = [
            [values[n - j] % prime for j in range(1, degree + 1)]
            for n in range(degree, len(values))
        ]
        augmented = [
            [*row, -values[n] % prime] for n, row in enumerate(rows, start=degree)
        ]
        if nmod_mat(rows, prime).rank() == nmod_mat(augmented, prime).rank():
            return degree
    return len(values)


def weighted_budget(ds: list[int], weight: int) -> None:
    """Check the complete weighted triangular condition of L804."""
    r, diagonal = len(ds), abs(ds[0])
    require(
        r >= 4 and 1 <= diagonal <= 16 and weight**2 <= 2**r, 'weighted budget domain'
    )
    total, power16, power_d = 0, 1, 1
    for value in ds[1:]:
        total = 16 * total + abs(value) * power_d
        power16 *= 16
        power_d *= diagonal
        require(total <= power16 - power_d, 'every weighted triangular partial sum')


def first_failure(a: list[int], g: fmpz_poly, n: int) -> dict[str, Any]:
    """L804's full integer formula, including nonunit diagonals."""
    e, r = g.degree(), n // 2
    s = 2 * r + 1 - n
    require(len(a) == 3 * r + 1 and e >= 2 and n >= 2 * e, 'degree room')
    require(all(value in (-1, 1) for value in a), 'sign domain')
    weight = sum(abs(int(c)) for c in g.coeffs())
    require(g[0] % 23 != 0 and g(1) == 0, 'normalized recurrence domain')
    gf = g * fmpz_poly(a)
    require(all(gf[j] == 0 for j in range(e + 1, n)), 'all pre-failure zeros')
    delta = int(gf[n])
    require(delta != 0 and delta % 2 == 0 and abs(delta) <= weight, 'first discrepancy')
    ds = [int(gf[n + j]) // 2 for j in range(r)]
    require(all(gf[n + j] == 2 * ds[j] for j in range(r)), 'integer half-discrepancies')
    require(all(abs(value) <= weight // 2 for value in ds), 'all triangular entries')
    d = ds[0]
    require(d % 23 != 0, 'full triangular rank over23')
    if weight > 16:
        weighted_budget(ds, weight)
    terms = [(j, c) for j, c in enumerate(ds) if j and c]
    powers = [1]
    for _ in range(r):
        powers.append(powers[-1] * d)
    h = a[2 * r + 1 :]
    u: list[int] = []
    for i in range(r):
        u.append(
            powers[i] * h[i]
            - sum(c * powers[j - 1] * u[i - j] for j, c in terms if j <= i)
        )
    v = [powers[r - i - 1] * value for i, value in enumerate(u)]
    require(
        (fmpz_poly(ds) * fmpz_poly(v)).truncate(r) == powers[r] * fmpz_poly(h),
        'entire adjugate solution identity',
    )
    q = 2 * powers[r] - (g * fmpz_poly(v)).left_shift(s)
    product = q * fmpz_poly(a)
    require(q.degree() <= 2 * r, 'same-level selector degree')
    require(
        all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)),
        'every original integral kernel equation',
    )
    require(q(1) == 2 * powers[r] and int(q(1)) % 23 != 0, 'integral modular escape')
    height = max(abs(int(c)) for c in q.coeffs())
    if weight <= 16:
        require(height <= 2 * weight**r, 'weight-sixteen height bound')
    else:
        require(max(map(abs, v)) <= 16 ** (r - 1), 'weighted adjugate bound')
        require(
            height <= 2 * abs(d) ** r + weight * 16 ** (r - 1), 'weighted height bound'
        )
    require(height**2 <= 2 ** (9 * r), 'fixed c=9/2')
    return {
        'r': r,
        's': s,
        'delta': delta,
        'height': height,
        'sum': int(q(1)),
        'Q': coefficients(q),
    }


def controls(arithmetic: ModuleType) -> None:
    """Direct small calculations on both sides of each important boundary."""
    x = fmpz_poly([0, 1])
    for g in [[1, -1, 1], [1, 0, 1, -1], [2, -3, 0, 1]]:
        polynomial = fmpz_poly(g)
        degree = 2 * (len(g) - 2)
        for j in range(len(g) - 1):
            row = remainder_row(g, j, degree)
            require(
                row == [int((x**k % polynomial)[j]) for k in range(degree + 1)],
                'direct polynomial remainder row',
            )
        for shift in [0, 1, 7]:
            values = [2, -5, 3, 0, 7]
            actual = fmpz_poly(reduce_shift(values, shift, g))
            require(
                actual == fmpz_poly(values).left_shift(shift) % polynomial,
                'sparse reduction versus polynomial division',
            )
    left = [(j % 7 - 3) * 10**40 for j in range(39)]
    right = [1 if j % 3 else -1 for j in range(53)]
    block = arithmetic.convolution_window(left, right, 17, 65, block=11)
    direct = fmpz_poly(left) * fmpz_poly(right)
    require(
        all(block[j] == direct[j] for j in range(17, 66)),
        'bounded convolution boundaries',
    )

    # Triangular construction: both parities, W=16, and |d|>1.
    for scale in [1, 2, 4, 8]:
        for n in [4, 5, 8, 9]:
            r = n // 2
            a = [(-1) ** j for j in range(3 * r + 1)]
            a[n] *= -1
            g = scale * (1 - x**2)
            result = first_failure(a, g, n)
            values = [a[j] - a[j - 1] for j in range(2, len(a))]
            before = direct_complexity(values[: n - 2], 23)
            after = direct_complexity(values[: n - 1], 23)
            require(
                before == 1 and after >= n - 2, 'actual jump by independent dense ranks'
            )
            rows = [[a[2 * r + 1 + i - k] for k in range(2 * r + 1)] for i in range(r)]
            require(
                nmod_mat(rows, 23).rank() == r
                and nmod_mat([*rows, [1] * (2 * r + 1)], 23).rank() == r + 1,
                'direct same-level full and untrapped ranks',
            )
            matrix = fmpz_mat(rows)
            q = result['Q'] + [0] * (2 * r + 1 - len(result['Q']))
            require(
                matrix * fmpz_mat([[c] for c in q]) == fmpz_mat(r, 1),
                'dense kernel check',
            )
            damaged = q[:]
            damaged[0] -= (-scale) ** r  # Delete half the constant correction.
            require(
                matrix * fmpz_mat([[c] for c in damaged]) != fmpz_mat(r, 1),
                'missing factor two is rejected',
            )
            if scale <= 4:
                require(
                    direct_complexity(values[: n - 2], 5) == 1
                    and direct_complexity(values[: n - 1], 5) > 1
                    and sum(q) % 5 != 0,
                    'prime5 weight-eight variant',
                )

    # The weighted version also accepts W>16. It charges the actual
    # ordered discrepancies, not their unweighted maximum.
    for n in [18, 19]:
        r = n // 2
        a = [(-1) ** j for j in range(3 * r + 1)]
        a[n] *= -1
        first_failure(a, 9 * (1 - x**2), n)
        differences = [a[j] - a[j - 1] for j in range(2, len(a))]
        require(
            direct_complexity(differences[: n - 2], 23) == 1
            and direct_complexity(differences[: n - 1], 23) >= n - 2,
            'weight-eighteen actual jump',
        )
    r, n = 12, 24
    a = [1] + [-1 if (j - 1) % r == 0 else 1 for j in range(1, 3 * r + 1)]
    a[n] *= -1
    result = first_failure(a, 16 * (1 - x**r), n)
    differences = [a[j] - a[j - 1] for j in range(2, len(a))]
    require(
        direct_complexity(differences[: n - 2], 23) == r - 1
        and direct_complexity(differences[: n - 1], 23) > r - 1,
        'weight-thirty-two actual jump with diagonal sixteen',
    )
    require(result['sum'] % 23 != 0, 'weighted endpoint escape')
    weighted_budget([1, 15, *([0] * 10)], 32)
    require(
        rejects(lambda: weighted_budget([1, 16, *([0] * 10)], 32)),
        'first weighted partial-sum failure is rejected',
    )
    require(
        rejects(lambda: weighted_budget([1, 0, 256, *([0] * 9)], 32)),
        'later weighted partial-sum failure is rejected',
    )

    # A recurrence supplied without minimality need not certify the jump.
    a = [1, 1, -1, 1, -1, 1, -1]
    g = (1 - x**2) * (1 + x)
    matrix = fmpz_mat([[a[5], a[4], a[3], a[2], a[1]], [a[6], a[5], a[4], a[3], a[2]]])
    require(matrix.rank() == 1, 'nonminimal control has smaller row rank')
    # Supplying a recurrence alone must not certify an actual jump.
    require(
        direct_complexity([a[j] - a[j - 1] for j in range(2, 5)], 23) == 1
        and g.degree() - 1 == 2,
        'wrong minimal-degree hypothesis is detected',
    )
    require(
        rejects(lambda: first_failure([1] * 7, 1 - x**2, 4)),
        'absent first failure is rejected',
    )

    for r in [2, 3, 5]:
        a = [1 if (j * j + 3 * j + r) % 7 < 3 else -1 for j in range(3 * r + 1)]
        direct_max = max(
            1750 * length - 231 * (i + k)
            for k in range(1, 3 * r)
            for i in range(1, 3 * r - k + 1)
            for length in range(1, 3 * r - k - i + 2)
            if all(a[i + j] * a[i + k + j] == a[i] * a[i + k] for j in range(length))
        )
        require(
            arithmetic.signed_scan(a, r)['maximum']['bound'] == direct_max,
            'complete signed scan versus direct interval enumeration',
        )
    # These Hankel tests have explicit nonsingular and singular dense matrices.
    for size in [2, 3, 4]:
        values = [int(j == size - 1) for j in range(2 * size - 1)]
        require(
            nmod_mat(
                [[values[i + j] for j in range(size)] for i in range(size)], 23
            ).rank()
            == arithmetic.hankel_rank_certificate(values, size, 23),
            'dense rank certificate control',
        )
        require(
            rejects(
                lambda size=size: arithmetic.hankel_rank_certificate(
                    [0] * (2 * size - 1), size, 23
                )
            ),
            'singular rank certificate is rejected',
        )


def literal_checks(
    record: dict[str, Any], arithmetic: ModuleType, checker: Checker
) -> fmpz_poly:
    """Qualify the actual first window, then certify the later selected level."""
    a, channels = record['a'], record['channels']
    r0, prime, n = record['base_r'], record['prime'], record['defect_index']
    require(
        (record['t'], record['q'], r0, prime, n) == (16, 509, 8191, 23, 24574),
        'literal construction parameters',
    )
    require(
        len(channels) == 16 and [len(c) for c in channels] == [509] * 15 + [4],
        'channel lengths',
    )
    require(
        channels[-1] == [1, 1, 1, -1]
        and all(c in (-1, 1) for row in channels for c in row),
        'literal sign channels',
    )
    require(len(a) == 36862 and all(c in (-1, 1) for c in a), 'complete literal word')
    regenerated = [1] + [
        channels[(j - 1) % 16][((j - 1) // 16) % len(channels[(j - 1) % 16])]
        for j in range(1, len(a))
    ]
    regenerated[n] *= -1
    require(a == regenerated, 'one prescribed defect in the literal channel source')
    checker.check('literal signs, channels, and single-defect continuation', True)

    base = a[: 3 * r0 + 1]
    qualification = arithmetic.qualification(base, r0, prime)
    require(
        qualification == record['base_qualification'],
        'fresh complete base qualification',
    )
    require(
        qualification['complexities'] == [8190, 8191]
        and qualification['window_ranks'] == [8191, 8192],
        'actual base jump and ranks',
    )
    require(
        qualification['scan']['maximal_runs'] == 150968604
        and qualification['scan']['maximum']['bound'] == 14630,
        'base complete signed scan',
    )
    checker.check(
        'base actual jump, separate same-prime ranks, and complete signed scan', True
    )

    x = fmpz_poly([0, 1])
    g = (1 - x**8144) * (1 + x**16 + x**32 + x**48)
    gf = g * fmpz_poly(a)
    require(
        g.degree() == r0 + 1 and g(1) == 0 and sum(map(abs, coefficients(g))) == 8,
        'height-one weight-eight recurrence',
    )
    require(
        all(gf[j] == 0 for j in range(g.degree() + 1, n)) and gf[n] == -2,
        'first recurrence failure with all prior zeros',
    )
    c, rem = divmod(g, 1 - x)
    require(
        not rem and c.degree() == 8191 and c[0] == 1, 'minimal difference recurrence'
    )
    # The independently certified complexity at length 16381 is 8191.
    # The same recurrence extends it through length N-2. Monotonicity and
    # L804's uniqueness proof certify the actual new jump without a huge
    # dense matrix or an unverified update formula.
    differences = [a[j] - a[j - 1] for j in range(2, n)]
    cg = c * fmpz_poly(differences)
    require(
        all(cg[j] == 0 for j in range(c.degree(), len(differences))),
        'entire old minimal recurrence through N-2 differences',
    )
    require(
        len(differences) == n - 2 and n - 2 >= 2 * c.degree(),
        'finite uniqueness threshold at the actual jump',
    )
    result = first_failure(a, g, n)
    weighted_budget([int(gf[n + j]) // 2 for j in range(result['r'])], 8)
    scan = arithmetic.signed_scan(a, result['r'])
    require(
        243**250 > 2**1981 and scan['maximum']['bound'] < 25 * result['r'],
        'later complete signed low-collision bound',
    )
    require(
        {**result, 'scan': scan} == record['first_failure'],
        'fresh entire first-failure certificate',
    )
    require(
        (result['r'], result['s'], result['height'], result['sum'])
        == (12287, 1, 385, -2),
        'stated later actual-level selector',
    )
    checker.check(
        'minimal recurrence, first nonzero discrepancy, and actual later jump', True
    )
    checker.check(
        'triangular rank, every integral selector equation, escape, and fixed height rate',
        True,
    )
    checker.check('later complete signed scan and retained height-385 selector', True)
    print(
        json.dumps(
            {
                'base_r': r0,
                'new_r': result['r'],
                'new_height': result['height'],
                'new_sum': result['sum'],
                'new_complexity_lower': n - 1 - c.degree(),
                'new_scan': scan,
            },
            sort_keys=True,
        ),
        flush=True,
    )
    return g


def primitive_quotient(
    record: dict[str, Any], g: fmpz_poly, arithmetic: ModuleType, checker: Checker
) -> None:
    """Reconstruct the entire primitive quotient, then the all-witness bound."""
    started = time.monotonic()
    r = record['base_r']
    a = record['a'][: 3 * r + 1]
    h = (g * fmpz_poly(a)).truncate(g.degree() + 1)
    divisor, inverse, other = fmpq_poly(h).xgcd(fmpq_poly(g))
    require(divisor == 1, 'coprime rational numerator and denominator')
    # Only the inverse numerator is needed. A dense rational product after
    # xgcd has an avoidable peak; exact sparse monic division suffices.
    del divisor, other
    numerator = inverse.numer()
    del inverse
    values = coefficients(numerator)
    del numerator
    gc.collect()
    values = reduce_shift(values, 3 * r + 1, coefficients(g))
    content = math.gcd(*values)
    require(content > 0, 'nonzero quotient relation')
    values = [value // content for value in values]
    last = next(value for value in reversed(values) if value)
    if last < 0:
        values = [-value for value in values]
    require(math.gcd(*values) == 1, 'primitive quotient generator')
    product = arithmetic.convolution_window(
        values, a, 2 * r + 1, 3 * r, block=256, progress=True
    )
    require(
        all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)),
        'all exact integer quotient kernel equations',
    )
    del product
    require(sum(values) % 23 == 17, 'primitive quotient is an integral modular escape')
    checker.check(
        'fresh primitive rank-one quotient and every integer kernel equation', True
    )

    retained = record['base_quotient']
    selected = max(range(len(values)), key=lambda j: abs(values[j]))
    height = abs(values[selected])
    row = remainder_row(coefficients(g), selected, 2 * r)
    norm = sum(map(abs, row))
    require(
        selected == retained['selected']
        and values[selected] == int(retained['R_selected']),
        'retained exact maximizing coefficient',
    )
    require(
        row == retained['row'] and norm == retained['row_norm'] == 258,
        'complete retained remainder row and exact operator norm',
    )
    require(
        height.bit_length() == retained['height_bits'] == 41023
        and sum(values) % 23 == retained['sum_mod23'],
        'stated primitive height and sum',
    )
    require(
        height > norm * 2 ** (5 * r),
        'all-witness lower bound strictly exceeds rate five',
    )
    require(height < 2**41023, 'constructive full-span upper bound')
    require(
        (height + norm - 1) // norm > 2**41013,
        'stated conservative integer lower bound',
    )
    checker.check(
        'whole quotient functional proves every full span and every escape exceeds 2^(5r)',
        True,
    )
    checker.check(
        'height upper bound and exact comparison in the selector coordinates', True
    )
    # A changed constant coefficient violates every original kernel row.
    require(
        all(a[j] != 0 for j in range(2 * r + 1, 3 * r + 1)),
        'generator-plus-one corruption has nonzero residual in every row',
    )
    damaged_row = row[:]
    damaged_row[0] += 1
    require(
        rejects(
            lambda: require(
                damaged_row == remainder_row(coefficients(g), selected, 2 * r),
                'remainder row mismatch',
            )
        ),
        'corrupt quotient row is rejected',
    )
    require(
        math.gcd(*(2 * value for value in values)) == 2,
        'nonprimitive generator is detected',
    )
    checker.check('generator, remainder-row, and primitivity failure controls', True)
    print(
        json.dumps(
            {
                'r': r,
                'selected': selected,
                'height_bits': height.bit_length(),
                'row_norm': norm,
                'sum_mod23': sum(values) % 23,
                'lower_bits': ((height + norm - 1) // norm).bit_length(),
                'above_2_to_5r': True,
                'seconds': time.monotonic() - started,
            },
            sort_keys=True,
        ),
        flush=True,
    )


def main() -> int:
    """Run fresh exact evidence and report reduced coverage explicitly."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        arithmetic = load_helper()
        controls(arithmetic)
        checker.check(
            'small dense, polynomial, parity, weight, and corrupted-input controls',
            True,
        )
        record = json.loads((HERE / 'assets/window.json').read_text())
        g = literal_checks(record, arithmetic, checker)
        if args.quick:
            print(
                'QUICK: no large quotient reconstruction or all-witness height verdict.',
                flush=True,
            )
        else:
            primitive_quotient(record, g, arithmetic, checker)
    except (ArithmeticError, ValueError, OSError, KeyError, TypeError) as error:
        checker.check(
            'complete actual-jump height separation certificate', False, str(error)
        )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
