# evidence: full
"""Check first-failure selection without a minimality assumption.

Small exact controls distinguish the recurrence order allowance from the
degree of its connection polynomial. Nonminimal multiples and finite
transients are accepted after a sufficiently long prefix. A short-prefix
counterexample shows why the length hypothesis is necessary. Dense field
matrices independently check the actual jumps and both same-level ranks.

The literal large example has a qualifying r=8192 window whose last
integer direction exceeds 2^(5r), although its minimal connection has
degree 8191 and its complexity is 8192. A later first failure gives an
actual qualifying r=12288 selector of height 383 and sum 2. Full mode
reconstructs the entire primitive quotient from the literal signs.
--quick omits that reconstruction and makes no all-witness height claim.

Arithmetic is exact, with one FLINT thread and no external source theorem.
The declared public code dependencies are L803's elementary polynomial
utilities and L799's rank, complete signed-scan and convolution helper.
No private input, discovery cache, stored verdict or file output is used.
Run from the repository root:
uv run --no-sync python wiki/theory/g2_divergence/L805_long_prefix_first_failure_selector/evidence/main.py
"""

from __future__ import annotations

import gc
import importlib.util
import json
import math
import sys
import time
from pathlib import Path
from types import ModuleType
from typing import Any

from flint import ctx, fmpq_poly, fmpz_mat, fmpz_poly, nmod_mat

from tools import Checker, evidence_parser

ctx.threads = 1
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent
UTILITIES = HERE.parents[1] / 'L803_actual_jump_height_separation/evidence/main.py'


def require(condition: bool, message: str) -> None:
    """Keep all mathematical checks active under python -O."""
    if not condition:
        raise ArithmeticError(message)


def load_utilities() -> ModuleType:
    """Load the named public arithmetic dependency without running its main."""
    spec = importlib.util.spec_from_file_location('first_failure_utilities', UTILITIES)
    if spec is None or spec.loader is None:
        raise ArithmeticError('unavailable public utilities')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def first_failure(
    a: list[int], g: fmpz_poly, order: int, n: int, prime: int, util: ModuleType
) -> dict[str, Any]:
    """Construct and check the integer selector with an order upper bound."""
    r, e = n // 2, g.degree()
    s = 2 * r + 1 - n
    require(prime in (5, 23) and order >= 1, 'prime and order domain')
    require(n >= 2 * order + 2 and 1 <= e <= order + 1, 'long-prefix threshold')
    require(len(a) == 3 * r + 1 and all(c in (-1, 1) for c in a), 'literal signs')
    require(g(1) == 0 and g[0] % prime != 0, 'initial recurrence unit')
    gf = g * fmpz_poly(a)
    require(
        all(gf[j] == 0 for j in range(order + 2, n)),
        'every exact prefix recurrence equation',
    )
    delta = int(gf[n])
    require(delta % prime != 0 and delta % 2 == 0, 'first discrepancy is a unit')
    ds = [int(gf[n + j]) // 2 for j in range(r)]
    require(all(gf[n + j] == 2 * ds[j] for j in range(r)), 'integral discrepancies')
    weight = sum(abs(int(c)) for c in g.coeffs())
    require(all(abs(value) <= weight // 2 for value in ds), 'entry bounds')
    d = ds[0]
    require(d % prime != 0, 'triangular diagonal is a unit')
    if weight > 16:
        util.weighted_budget(ds, weight)

    # These are exactly the hypotheses of the cross-polynomial jump proof.
    c, rem = divmod(g, fmpz_poly([1, -1]))
    require(not rem and c.degree() <= order and c[0] % prime != 0, 'connection')
    differences = fmpz_poly([a[j] - a[j - 1] for j in range(2, n + 1)])
    cb = c * differences
    require(
        all(cb[j] == 0 for j in range(order, n - 2)) and cb[n - 2] == delta,
        'whole recurrence prefix and first difference discrepancy',
    )
    # No minimality or denominator-degree equality enters this calculation.
    powers = [1]
    for _ in range(r):
        powers.append(powers[-1] * d)
    terms = [(j, value) for j, value in enumerate(ds) if j and value]
    h = a[2 * r + 1 :]
    u: list[int] = []
    for i in range(r):
        u.append(
            powers[i] * h[i]
            - sum(value * powers[j - 1] * u[i - j] for j, value in terms if j <= i)
        )
    v = [powers[r - i - 1] * value for i, value in enumerate(u)]
    require(
        (fmpz_poly(ds) * fmpz_poly(v)).truncate(r) == powers[r] * fmpz_poly(h),
        'entire integer triangular solution',
    )
    # Check all coefficients that comprise the upper-triangular zeros too.
    require(
        n - r + 1 >= order + 2 and all(gf[j] == 0 for j in range(n - r + 1, n)),
        'entire triangular pivot certificate',
    )
    q = 2 * powers[r] - (g * fmpz_poly(v)).left_shift(s)
    product = q * fmpz_poly(a)
    require(q.degree() <= 2 * r, 'same-level polynomial degree')
    require(
        all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)),
        'every original integral kernel equation',
    )
    require(q(1) == 2 * powers[r] and int(q(1)) % prime != 0, 'integral escape')
    height = max(abs(int(value)) for value in q.coeffs())
    if weight <= 16:
        require(height <= 2 * weight**r, 'bounded-weight height estimate')
    else:
        require(max(map(abs, v)) <= 16 ** (r - 1), 'weighted adjugate estimate')
        require(
            height <= 2 * abs(d) ** r + weight * 16 ** (r - 1),
            'weighted height estimate',
        )
    require(height**2 <= 2 ** (9 * r), 'single fixed rate c=9/2')
    return {
        'N': n,
        'order': order,
        'r': r,
        's': s,
        'd': d,
        'height': height,
        'sum': int(q(1)),
        'Q': util.coefficients(q),
    }


def dense_check(
    a: list[int], g: fmpz_poly, order: int, n: int, prime: int, util: ModuleType
) -> tuple[int, int]:
    """Independent dense rank and original-coordinate checks on small inputs."""
    result = first_failure(a, g, order, n, prime, util)
    differences = [a[j] - a[j - 1] for j in range(2, n + 1)]
    before = util.direct_complexity(differences[:-1], prime)
    after = util.direct_complexity(differences, prime)
    require(before <= order and after >= n - 1 - order > order, 'dense actual jump')
    r = n // 2
    rows = [[a[2 * r + 1 + i - k] for k in range(2 * r + 1)] for i in range(r)]
    require(
        nmod_mat(rows, prime).rank() == r
        and nmod_mat([*rows, [1] * (2 * r + 1)], prime).rank() == r + 1,
        'dense same-level full and untrapped ranks',
    )
    matrix = fmpz_mat(rows)
    q = result['Q'] + [0] * (2 * r + 1 - len(result['Q']))
    require(
        matrix * fmpz_mat([[c] for c in q]) == fmpz_mat(r, 1), 'dense integer kernel'
    )
    q[0] -= result['d'] ** r
    require(
        matrix * fmpz_mat([[c] for c in q]) != fmpz_mat(r, 1),
        'missing factor two fails',
    )
    return before, after


def controls(util: ModuleType, arithmetic: ModuleType) -> None:
    """Test the revised hypothesis and both sides of its length boundary."""
    x = fmpz_poly([0, 1])
    for prime in (5, 23):
        for n in (6, 7, 10, 11):
            r = n // 2
            a = [(-1) ** j for j in range(3 * r + 1)]
            a[n] *= -1
            for multiplier in (1 + x, 1 + 2 * x):
                g = (1 - x**2) * multiplier
                before, _ = dense_check(a, g, 2, n, prime, util)
                require(before == 1 < 2, 'genuinely nonminimal supplied recurrence')
            # A finite transient makes the numerator, not the connection
            # degree, determine the old complexity.
            a[1] *= -1
            before, _ = dense_check(a, 1 - x**2, 2, n, prime, util)
            require(before == 2 and (1 + x).degree() == 1, 'numerator-dominated order')
        for scale in (2, 4, 8):
            n, order = 8, 2
            a = [(-1) ** j for j in range(3 * (n // 2) + 1)]
            a[n] *= -1
            dense_check(a, scale * (1 - x**2), order, n, prime, util)
        # Nonminimal and transient simultaneously, with both index parities.
        for n in (8, 9):
            a = [(-1) ** j for j in range(3 * (n // 2) + 1)]
            a[1] *= -1
            a[n] *= -1
            before, _ = dense_check(a, (1 - x**2) * (1 + x), 3, n, prime, util)
            require(before == 2 < 3, 'nonminimal transient input')

    # A first failure with m=2L-1 can leave complexity unchanged.
    a = [1, 1, -1, -1, 1, -1, 1]
    g = (1 - x) * (1 + x**2)
    gf = g * fmpz_poly(a)
    require(gf[4] == 0 and gf[5] == -2, 'short-prefix first failure')
    differences = [a[j] - a[j - 1] for j in range(2, 6)]
    for prime in (5, 23):
        require(
            util.direct_complexity(differences[:3], prime)
            == util.direct_complexity(differences, prime)
            == 2,
            'short-prefix failure is not an actual jump',
        )
        require(
            util.rejects(lambda prime=prime: first_failure(a, g, 2, 5, prime, util)),
            'length threshold is enforced',
        )
    require(
        util.rejects(lambda: first_failure([1] * 10, 1 - x**2, 2, 6, 23, util)),
        'absent failure is rejected',
    )
    a = [(-1) ** j for j in range(13)]
    a[8] *= -1
    require(
        util.rejects(lambda: first_failure(a, 5 * (1 - x**2), 2, 8, 5, util)),
        'nonunit initial coefficient is rejected',
    )
    damaged = a[:]
    damaged[6] *= -1
    require(
        util.rejects(lambda: first_failure(damaged, 1 - x**2, 2, 8, 23, util)),
        'an earlier failure is rejected',
    )
    for prime in (5, 23):
        for n in (18, 19):
            a = [(-1) ** j for j in range(3 * (n // 2) + 1)]
            a[n] *= -1
            dense_check(a, 9 * (1 - x**2), 2, n, prime, util)
        r, n = 12, 24
        a = [1] + [-1 if (j - 1) % r == 0 else 1 for j in range(1, 3 * r + 1)]
        a[n] *= -1
        dense_check(a, 16 * (1 - x**r), r - 1, n, prime, util)
    util.weighted_budget([1, 15, *([0] * 10)], 32)
    require(
        util.rejects(lambda: util.weighted_budget([1, 16, *([0] * 10)], 32)),
        'early weighted partial-sum violation is rejected',
    )
    require(
        util.rejects(lambda: util.weighted_budget([1, 0, 256, *([0] * 9)], 32)),
        'late weighted partial-sum violation is rejected',
    )
    # Independent small controls of the imported arithmetic used below.
    for coefficients in ([1, -1, 1], [1, 0, 1, -1], [2, -3, 0, 1]):
        polynomial = fmpz_poly(coefficients)
        e = polynomial.degree()
        for j in range(e):
            require(
                util.remainder_row(coefficients, j, 2 * e)
                == [int((x**k % polynomial)[j]) for k in range(2 * e + 1)],
                'complete remainder row versus direct division',
            )
        for shift in (0, 1, 7):
            values = [2, -5, 3, 0, 7]
            require(
                fmpz_poly(util.reduce_shift(values, shift, coefficients))
                == fmpz_poly(values).left_shift(shift) % polynomial,
                'sparse shifted reduction versus direct division',
            )
    left, right = (
        [(j % 7 - 3) * 10**40 for j in range(39)],
        [(-1) ** j for j in range(53)],
    )
    block = arithmetic.convolution_window(left, right, 17, 65, block=11)
    direct = fmpz_poly(left) * fmpz_poly(right)
    require(
        all(block[j] == direct[j] for j in range(17, 66)), 'block convolution bounds'
    )
    for r in (2, 3, 5):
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
            'complete signed scan versus all small intervals',
        )
    for size in (2, 3, 4):
        values = [int(j == size - 1) for j in range(2 * size - 1)]
        require(
            nmod_mat(
                [[values[i + j] for j in range(size)] for i in range(size)], 23
            ).rank()
            == arithmetic.hankel_rank_certificate(values, size, 23),
            'polynomial rank certificate versus dense matrix',
        )
        require(
            util.rejects(
                lambda size=size: arithmetic.hankel_rank_certificate(
                    [0] * (2 * size - 1), size, 23
                )
            ),
            'singular certificate rejected',
        )


def literal_checks(
    record: dict[str, Any], util: ModuleType, arithmetic: ModuleType, checker: Checker
) -> fmpz_poly:
    """Qualify the transient word and check its entire later selector."""
    a, channels = record['a'], record['channels']
    r, n = record['base_r'], record['defect_index']
    require((r, n, record['prime']) == (8192, 24577, 23), 'literal parameters')
    require(
        len(channels) == 16 and [len(c) for c in channels] == [509] * 15 + [4],
        'literal channel lengths',
    )
    require(channels[-1] == [1, 1, 1, -1], 'last literal channel')
    require(all(c in (-1, 1) for row in channels for c in row), 'channel signs')
    require(len(a) == 36865 and all(c in (-1, 1) for c in a), 'entire literal word')
    expected = [1, 1] + [
        channels[(j - 2) % 16][((j - 2) // 16) % len(channels[(j - 2) % 16])]
        for j in range(2, len(a))
    ]
    expected[n] *= -1
    require(a == expected, 'one initial transient and one later prescribed defect')
    qualification = arithmetic.qualification(a[: 3 * r + 1], r, 23)
    require(
        qualification == record['base_qualification'], 'fresh whole base qualification'
    )
    require(
        qualification['complexities'] == [8191, 8192]
        and qualification['window_ranks'] == [8192, 8193],
        'actual base jump and both ranks',
    )
    checker.check(
        'literal input, actual base jump, both ranks and complete signed scan', True
    )
    x = fmpz_poly([0, 1])
    g = (1 - x**8144) * (1 + x**16 + x**32 + x**48)
    gf = g * fmpz_poly(a)
    require(
        g.degree() == r and g(1) == 0 and g[0] == 1 and g[r] == -1,
        'unit-leading exact recurrence',
    )
    require(
        gf[r + 1] == -2 and all(gf[j] == 0 for j in range(r + 2, n)) and gf[n] == 2,
        'entire transient, long exact prefix and first failure',
    )
    c, remainder = divmod(g, 1 - x)
    require(not remainder and c.degree() == r - 1, 'connection has smaller degree')
    cb = c * fmpz_poly([a[j] - a[j - 1] for j in range(2, n)])
    require(
        cb[r - 1] == -2 and all(cb[j] == 0 for j in range(r, n - 2)),
        'numerator-dominated recurrence through the entire old prefix',
    )
    # Lower bound: independent base jump. Upper bound: this whole recurrence.
    # Therefore the later old complexity is exactly r, while deg C=r-1.
    require(n - 2 >= 2 * r, 'long enough for uniqueness of the minimal connection')
    checker.check(
        'finite transient separates actual order from connection degree', True
    )
    result = first_failure(a, g, r, n, 23, util)
    util.weighted_budget([int(gf[n + j]) // 2 for j in range(result['r'])], 8)
    scan = arithmetic.signed_scan(a, result['r'])
    require(
        243**250 > 2**1981 and scan['maximum']['bound'] < 25 * result['r'], 'low score'
    )
    require(
        {**result, 'scan': scan} == record['first_failure'], 'entire later certificate'
    )
    require(
        (result['r'], result['height'], result['sum']) == (12288, 383, 2),
        'stated later selector',
    )
    checker.check(
        'long-prefix actual jump, triangular ranks, every integer equation and escape',
        True,
    )
    checker.check(
        'later complete signed scan, height 383 and the fixed rate c=9/2', True
    )
    print(
        json.dumps(
            {
                'base_qualification': qualification,
                'new_r': result['r'],
                'new_height': result['height'],
                'new_sum': result['sum'],
                'new_complexity_lower': n - 1 - r,
                'new_scan': scan,
            },
            sort_keys=True,
        ),
        flush=True,
    )
    return g


def quotient_check(
    record: dict[str, Any],
    g: fmpz_poly,
    util: ModuleType,
    arithmetic: ModuleType,
    checker: Checker,
) -> None:
    """Reconstruct the primitive reduced coordinates and every kernel equation."""
    started = time.monotonic()
    r = record['base_r']
    a = record['a'][: 3 * r + 1]
    h = (g * fmpz_poly(a)).truncate(r + 2)
    divisor, inverse, other = fmpq_poly(h).xgcd(fmpq_poly(g))
    require(divisor == 1, 'coprime rational numerator and recurrence')
    del divisor, other
    numerator = inverse.numer()
    del inverse
    values = util.coefficients(numerator)
    del numerator
    gc.collect()
    values = util.reduce_shift(values, 3 * r + 1, util.coefficients(g))
    content = math.gcd(*values)
    require(content > 0, 'nonzero reduced relation')
    values = [value // content for value in values]
    selected = record['quotient']['selected']
    if values[selected] < 0:
        values = [-value for value in values]
    require(math.gcd(*values) == 1, 'primitive remainder proposal')
    k = sum(value * a[2 * r + 1 - j] for j, value in enumerate(values))
    common = math.gcd(2, k)
    remainder_values = [2 * value // common for value in values]
    top_quotient = k // common
    require(
        math.gcd(*remainder_values, top_quotient) == 1,
        'primitive full reduced coordinates',
    )
    q = fmpz_poly(remainder_values) + top_quotient * g.left_shift(r)
    q_values = util.coefficients(q)
    require(q.degree() <= 2 * r, 'entire quotient generator degree')
    product = arithmetic.convolution_window(
        q_values, a, 2 * r + 1, 3 * r, block=256, progress=True
    )
    require(
        all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)),
        'every integral kernel row',
    )
    del product
    require(int(q(1)) % 23 != 0, 'primitive quotient escape')
    checker.check(
        'fresh primitive reduced generator and all original integer kernel equations',
        True,
    )
    retained = record['quotient']
    row = util.remainder_row(util.coefficients(g), selected, 2 * r)
    norm = sum(map(abs, row))
    selected_value = remainder_values[selected]
    require(
        row == retained['row'] and norm == retained['row_norm'] == 258,
        'complete reduced-coordinate row',
    )
    require(
        selected_value == int(retained['selected_value'])
        and selected == 42
        and common == retained['normalizing_gcd'] == 2,
        'exact retained coordinate and primitive division',
    )
    height = max(map(abs, q_values))
    require(
        height.bit_length() == retained['height_bits'] == 41023
        and selected_value.bit_length() == 41023,
        'whole original-coordinate height and selected coordinate',
    )
    require(
        selected_value > norm * 2 ** (5 * r), 'all-witness strict rate-five lower bound'
    )
    require(height < 2**41023, 'constructive upper bound')
    require(sum(abs(v) for v in util.coefficients(g)) == 8, 'short kernel directions')
    require(
        util.reduce_shift(q_values, 0, util.coefficients(g)) == remainder_values,
        'whole monic reduction of the original generator',
    )
    checker.check(
        'whole remainder functional and primitive quotient force both all-witness bounds',
        True,
    )
    damaged = row[:]
    damaged[0] += 1
    require(
        util.rejects(
            lambda: require(
                damaged == util.remainder_row(util.coefficients(g), selected, 2 * r),
                'row',
            )
        ),
        'corrupt remainder row rejected',
    )
    require(
        math.gcd(*(2 * value for value in remainder_values), 2 * top_quotient) == 2,
        'nonprimitive reduced generator detected',
    )
    # Changing the constant coefficient adds a nonzero sign in every row.
    require(
        all(a[j] in (-1, 1) for j in range(2 * r + 1, 3 * r + 1)),
        'changed constant fails',
    )
    checker.check(
        'quotient row, primitivity and changed-coefficient failure controls', True
    )
    print(
        json.dumps(
            {
                'r': r,
                'selected': selected,
                'row_norm': norm,
                'height_bits': height.bit_length(),
                'sum_mod23': int(q(1)) % 23,
                'normalizing_gcd': common,
                'above_2_to_5r': True,
                'seconds': time.monotonic() - started,
            },
            sort_keys=True,
        ),
        flush=True,
    )


def main() -> int:
    """Run fresh exact checks and disclose any reduced coverage."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        util = load_utilities()
        arithmetic = util.load_helper()
        controls(util, arithmetic)
        checker.check(
            'nonminimal, transient, sharp length, weighted and dense arithmetic controls',
            True,
        )
        record = json.loads((HERE / 'assets/window.json').read_text())
        g = literal_checks(record, util, arithmetic, checker)
        if args.quick:
            print(
                'QUICK: no large primitive quotient or all-witness height conclusion.',
                flush=True,
            )
        else:
            quotient_check(record, g, util, arithmetic, checker)
    except (ArithmeticError, ValueError, OSError, KeyError, TypeError) as error:
        checker.check(
            'complete long-prefix first-failure certificate', False, str(error)
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
