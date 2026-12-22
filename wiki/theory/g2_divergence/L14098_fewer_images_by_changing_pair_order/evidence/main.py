"""Check the three local moment bounds and the mixed image exponent.

From the claim folder run uv run --no-sync python evidence/main.py.
Full mode needs a 64-bit C++17 compiler and GMP with C++ bindings.
Set CXX, CPPFLAGS and LDFLAGS as needed. Allow several minutes and
2 GB of free memory. Temporary executables are discarded.

The C++ programs check every row with integers at four-point order six
and pair orders ten and eleven. Floating point only proposes vectors.
Python rational intervals check the mesh bounds and the upper exponent
under the hypothesis that the image exponent is at least 0.906311.
With --quick the three vector bounds are assumed and only the scalar
checks run. The reduction to these inequalities is a paper argument.
"""

from __future__ import annotations

import os
import shlex
import subprocess
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

Interval = tuple[Q, Q]

DENOMINATOR = 10**8
FOUR = 637675795
TEN = 397089988
ELEVEN = 381937414
C_MIN = Q(1, 7)
C_MAX = Q('1.04') / 7
EARLY = Q('0.034')
LATE = Q('0.004')
TARGET = Q('0.906311')


def point(x: int | str | Q) -> Interval:
    """Represent a rational number by a singleton interval."""
    return Q(x), Q(x)


def add(x: Interval, y: Interval) -> Interval:
    """Add the two intervals."""
    return x[0] + y[0], x[1] + y[1]


def sub(x: Interval, y: Interval) -> Interval:
    """Subtract the second interval from the first."""
    return x[0] - y[1], x[1] - y[0]


def mul(x: Interval, y: Interval) -> Interval:
    """Enclose the product using the four corners."""
    values = [a * b for a in x for b in y]
    return min(values), max(values)


def div(x: Interval, y: Interval) -> Interval:
    """Divide by a positive interval."""
    if y[0] <= 0:
        raise ValueError('Nonpositive interval denominator')
    return mul(x, (1 / y[1], 1 / y[0]))


def small_ln(q: Q) -> Interval:
    """Enclose the natural logarithm on the interval from one to two."""
    # Bound twice the odd series for atanh through degree 79.
    if not 1 <= q <= 2:
        raise ValueError('Logarithm argument outside [1, 2]')
    z = (q - 1) / (q + 1)
    total = 2 * sum(z**n / n for n in range(1, 81, 2))
    tail = 2 * z**81 / (81 * (1 - z * z))
    scale = 10**32
    return Q(int(total * scale), scale), Q(int((total + tail) * scale) + 1, scale)


LN2 = small_ln(Q(2))


def log_point(x: Q) -> Interval:
    """Enclose the binary logarithm after extracting powers of two."""
    if x <= 0:
        raise ValueError('Nonpositive logarithm argument')
    shift = 0
    while x < 1:
        x *= 2
        shift -= 1
    while x > 2:
        x /= 2
        shift += 1
    return add(point(shift), div(small_ln(x), LN2))


def log(x: Interval) -> Interval:
    """Use monotonicity to enclose the binary logarithm."""
    return log_point(x[0])[0], log_point(x[1])[1]


def check_mesh(chk: Checker, p: Interval) -> None:
    """Check the contact threshold and the margins used on both meshes."""
    chk.check('Positive stopping increments and late width', Q(1, 2) < p[0] <= p[1] < 1)
    chk.check('Contact length at the upper endpoint', Q(20, 11) > 12 * C_MAX)
    chk.check('Early mesh slack', 7 * C_MIN == 1 and 7 * C_MAX > 1 + EARLY)
    chk.check('Propagation to a late observation', p[0] * C_MIN / 2 > EARLY + LATE)
    # The smaller width bound covers both matched groups before rounding.
    width = 6 * C_MIN - LATE / 14 - EARLY
    chk.check(
        'Matched widths and odd fractions',
        width > Q('0.8') and p[1] * (1 + EARLY / width) < Q('0.66'),
    )


def check_pairs(chk: Checker, p: Interval) -> Interval:
    """Check the pair penalties and return the post-mesh upper bound u for D."""
    e10 = mul(p, log(point('861/500')))
    e11 = mul(p, log(point('839/500')))
    f10 = div(log(point(Q(TEN, DENOMINATOR))), point(2))
    f11 = div(log(point(Q(ELEVEN, DENOMINATOR))), point(2))
    gamma10 = mul(point('20/11'), sub(f10, e10))
    gamma11 = mul(point('11/6'), sub(f11, e11))
    a = mul(point('11/20'), sub(gamma10, gamma11))
    b = sub(e10, mul(point('9/20'), gamma11))
    penalty = sub(e11, mul(point('5/11'), gamma11))
    chk.check('Signs in the mixed pair bound', min(a[0], b[0], penalty[0]) > 0)

    # First bound the gain for every candidate c, then use 7c = 1 + D.
    contact = point(12 * C_MAX)
    preliminary = sub(add(gamma11, mul(contact, a)), point(TARGET))
    gain = div(preliminary, add(b, a))
    chk.check(
        'Early gain before mesh selection',
        0 < gain[0] <= gain[1] < Q('0.032711') < EARLY,
    )
    g = add(gamma11, mul(point('12/7'), a))
    k = sub(b, mul(point('5/7'), a))
    chk.check('Positive post-mesh penalty', k[0] > 0)
    u = div(sub(g, point(TARGET)), k)
    chk.check(
        'Early gain after mesh selection',
        Q('0.03265509') < u[0] <= u[1] < Q('0.03265510') < EARLY,
    )
    return u


def check_curvatures(
    chk: Checker, p: Interval, u: Interval
) -> tuple[Interval, Interval]:
    """Bound the two matched widths and the resulting entropy penalties."""
    f = point(Q(1, 2) - LATE * Q(7, 168))
    chk.check('Matched gain fraction', 0 < f[0] < Q(6, 7))
    factor = div(p, mul(mul(point(4), sub(point(1), p)), LN2))
    width1 = mul(point('6/7'), add(point(1), u))
    width2 = add(point('6/7'), mul(sub(point('6/7'), f), u))
    c1 = div(factor, width1)
    c2 = div(mul(factor, mul(f, f)), width2)
    chk.check('Positive entropy penalties', min(c1[0], c2[0]) > 0)
    return c1, c2


def check_exponent(chk: Checker) -> None:
    """Check the late mesh and combine the two matches by a common tangent."""
    p = div(point(1), log(point(3)))
    check_mesh(chk, p)
    u = check_pairs(chk, p)
    q = sub(point(1), p)
    j = sub(point(0), log(q))
    h = sub(mul(q, j), mul(p, log(p)))
    r = log(point(Q(FOUR, DENOMINATOR)))
    c = sub(r, mul(mul(point(4), p), log(point('38/25'))))
    sigma = mul(point('3/7'), add(h, c))
    tau = sub(sigma, div(r, point(4)))
    chi = div(sub(j, h), point(2))
    delta = sub(div(j, point(2)), div(r, point(4)))
    chk.check('Matching slopes', min(tau[0], chi[0], delta[0]) > 0)
    late = div(sub(add(sigma, mul(tau, point(EARLY))), point(TARGET)), chi)
    chk.check(
        'Late gain from the first matching',
        0 < late[0] <= late[1] < Q('0.003297') < LATE,
    )

    # Include the omitted gain and the loss in the matched half.
    loss = add(mul(point('3/56'), r), div(delta, point(14)))
    w = add(
        sub(mul(point('3/4'), h), div(h, point(28))),
        sub(mul(point('3/14'), c), div(r, point(4))),
    )
    w = add(w, mul(loss, point(EARLY * Q(7, 12))))
    c1, c2 = check_curvatures(chk, p, u)
    ell = Q(1, 500)
    v = add(chi, mul(point(2 * ell), c1))
    chk.check('Positive weights for the tangent', min(w[0], v[0]) > 0)
    total = add(w, v)
    constant = add(sigma, div(mul(mul(w, c1), point(ell**2)), total))
    linear = sub(tau, div(mul(v, delta), mul(point(2), total)))
    quadratic = div(mul(v, c2), total)
    derivative = sub(linear, mul(point(2 * EARLY), quadratic))
    chk.check(
        'Increasing on the early gain range',
        quadratic[0] > 0 and derivative[0] > Q('0.212'),
    )
    bound = add(constant, mul(u, sub(linear, mul(quadratic, u))))
    chk.check(
        'Upper bound assuming image exponent at least 0.906311',
        Q('0.90630932') < bound[0] <= bound[1] < Q('0.9063094') < TARGET,
    )


def check_rows(
    chk: Checker, name: str, cases: list[tuple[list[str], int, int]]
) -> None:
    """Compile a verifier once and require each case's exact success line."""
    source = Path(__file__).resolve().parent / 'util' / f'verify_{name}.cpp'
    with TemporaryDirectory() as directory:
        binary = Path(directory) / name
        command = [
            *shlex.split(os.environ.get('CXX', 'c++')),
            '-O3',
            '-std=c++17',
            *shlex.split(os.environ.get('CPPFLAGS', '')),
            str(source),
            *shlex.split(os.environ.get('LDFLAGS', '')),
            '-lgmpxx',
            '-lgmp',
            '-o',
            str(binary),
        ]
        subprocess.run(command, check=True)  # noqa: S603 -- compile the bundled verifier
        for args, rows, cap in cases:
            result = subprocess.run(  # noqa: S603 -- run the temporary binary just built
                [str(binary), *args], check=True, stdout=subprocess.PIPE, text=True
            )
            expected = f'{rows} rows at {cap}/{DENOMINATOR}'
            chk.check(expected, result.stdout.strip() == expected)


def main() -> int:
    """Run all three integer comparisons unless a partial run was requested."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    check_exponent(chk)
    if args.quick:
        print('Partial check only. All three integer row checks are omitted.')
    else:
        check_rows(chk, 'four', [([], 5658372, FOUR)])
        check_rows(chk, 'pair', [(['10'], 33554432, TEN), (['11'], 8388608, ELEVEN)])
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
