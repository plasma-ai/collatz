"""Check the two local moment certificates and the adaptive descent exponent.

From the claim folder run uv run --no-sync python evidence/main.py.
Full mode needs a 64-bit C++17 compiler and GMP with C++ bindings.
Set CXX, CPPFLAGS and LDFLAGS as needed. Allow several minutes and
2 GB of free memory. Temporary executables are discarded.

Floating point iteration only proposes vectors. The two programs check
all 5658372 and 8388608 rows respectively using exact integers.
Python rational intervals check the logarithmic comparisons.
With --quick only the interval and exponent comparisons run.
The reduction to the two finite norms is a paper argument.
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
    # Bound twice the odd series for atanh through degree 59.
    if not 1 <= q <= 2:
        raise ValueError('Logarithm argument outside [1, 2]')
    z = (q - 1) / (q + 1)
    total = 2 * sum(z**n / n for n in range(1, 61, 2))
    tail = 2 * z**61 / (61 * (1 - z * z))
    scale = 10**24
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


def check_exponent(chk: Checker) -> None:
    """Enclose all logarithms, including the inputs to the entropy."""
    one = point(1)
    p = div(one, log(point(3)))
    q = sub(one, p)
    j = sub(point(0), log(q))
    h = sub(mul(q, j), mul(p, log(p)))
    r = log(point('5.68946523'))
    pl = mul(mul(point(4), p), log(point('1.47')))
    sigma = mul(point('7/16'), add(h, sub(r, pl)))
    tau = sub(sigma, div(r, point(4)))
    chi = div(sub(j, h), point(2))
    delta = sub(div(j, point(2)), div(r, point(4)))
    w = div(sub(mul(point(3), h), pl), point(4))
    t = sub(tau, div(mul(delta, chi), mul(point(2), add(chi, w))))
    d = mul(p, log(point('839/500')))
    f = div(log(point('3.81953330')), point(2))
    gamma = div(sub(f, d), point('6/11'))
    kappa = sub(d, mul(point('5/11'), gamma))
    chk.check(
        'Positive slopes and weights',
        all(x[0] > 0 for x in (kappa, chi, delta, w, t, tau)),
    )
    chk.check('Early contact length', 14 * Q('1.032') / 8 < Q(11, 6))
    a = Q('0.90679804')
    gain = div(sub(gamma, point(a)), kappa)
    chk.check('Maximum early gain', 0 < gain[0] <= gain[1] < Q('0.030'))
    late = sub(add(sigma, mul(tau, point('0.030'))), mul(chi, point('0.04')))
    chk.check('Large late gain', late[1] < Q('0.9067'))
    bound = div(add(mul(kappa, sigma), mul(t, gamma)), add(kappa, t))
    chk.check(
        'Combined upper exponent',
        Q('0.9067980383') < bound[0] <= bound[1] < Q('0.9067980384') < a,
    )
    for power, upper in [('0.99998', '0.9068'), ('0.5', '0.9534')]:
        chk.check(
            f'Descent to power {power}', 1 - (1 - a) * Q(power) + Q(5, 10**8) < Q(upper)
        )


def check_rows(chk: Checker, name: str, expected: str) -> None:
    """Build each fixed verifier independently and require its exact success line."""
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
        result = subprocess.run(  # noqa: S603 -- run the temporary binary just built
            [str(binary)], check=True, stdout=subprocess.PIPE, text=True
        )
        chk.check(expected, result.stdout.strip() == expected)


def main() -> int:
    """Run both integer verifiers unless a partial run was requested."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    check_exponent(chk)
    if args.quick:
        print('Partial check only. Both integer row checks are omitted.')
    else:
        check_rows(chk, 'four', '5658372 rows at 568946523/100000000')
        check_rows(chk, 'pair', '8388608 rows at 381953330/100000000')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
