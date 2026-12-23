"""Check the survivor factors for c = 5 with python3 -I -B survivors.py.

The verifier in survivors.cpp requires c++ with C++20 and __int128.
The proof gives the two recurrences and the continuation, interpolation
and rounding estimates.
"""

from __future__ import annotations

import subprocess
from fractions import Fraction
from math import factorial
from pathlib import Path
from tempfile import TemporaryDirectory

UNIT = 2**56
P = 45463280049301993
TAU = 452751216129820177
DEPTH = 1024
LAST = 54


def _check(name: str, condition: bool) -> None:
    """Require a strict enough margin for the stated bound."""
    if not condition:
        raise ArithmeticError(name)


def _series(k: int, sign: int) -> tuple[Fraction, Fraction]:
    """Enclose atanh(1/k) or atan(1/k) by a geometric remainder."""
    center = sum(Fraction(sign**j, (2 * j + 1) * k ** (2 * j + 1)) for j in range(40))
    error = Fraction(2, k**81)
    return center - error, center + error


def _scalar_bounds() -> None:
    """Verify the fixed-point constants and scalar estimates in the proof."""
    log2, log3 = _series(3, 1), _series(2, 1)  # half logarithms
    a, b = _series(5, -1), _series(239, -1)
    p0, p1 = log2[0] / log3[1], log2[1] / log3[0]
    t0, t1 = 32 * a[0] - 8 * b[1], 32 * a[1] - 8 * b[0]
    _check('Logarithm ratio', P <= UNIT * p0 <= UNIT * p1 < P + 1)
    _check('Twice pi', TAU <= UNIT * t0 <= UNIT * t1 < TAU + 1)
    _check('Walk parameter', Fraction(6309, 10000) < p0 < p1 < Fraction(631, 1000))

    # Convexity reduces the cutoff comparison to two endpoints.
    _check('Cutoff powers', 3**14 > 21**5 and 3**7 > 45**2)
    for height, power in [(Fraction(14, 5), 21), (Fraction(7, 2), 45)]:
        bound = 2 * (height + Fraction(64, 100)) + 10 * (height + 3) / power
        _check(f'Cutoff at {height}', bound < 10)
    fee = Fraction(117, 100)
    _check('One-bit phase', t1 * 5 / 27 < fee and 3 * p1 < 2)
    variance = p0 * (1 - p0)
    for name, slope, moment in [
        ('Forward', 1 - 4 * p1 / 3, 4 * variance / 3),
        ('Reverse', p0 - Fraction(1, 2), variance),
    ]:
        _check(f'{name} barrier', 10 * slope > fee and 10 * (3 * slope - moment) > fee)

    moment_bound = 3 * (1 + 1 / (2 * log3[0]))
    _check('Forward scaled moment', moment_bound < Fraction(574, 100))
    _check('Forward grid', Fraction(500, 2700) == Fraction(5, 27))
    _check('Forward interpolation', t1 * moment_bound / 5400 < Fraction(67, 10000))
    rho = Fraction(59, 100)
    _check('Weight ratio', (1 - p0) / p0 < rho)
    tail = rho ** (LAST + 1 - 4) * ((LAST + 1) / (1 - rho) + rho / (1 - rho) ** 2)
    _check('Omitted starting depths', tail < Fraction(1, 10**9))
    _check('Initial weighted mass', (2 - p0) / (1 - rho) + rho / (1 - rho) ** 2 < 7)


def _arithmetic_bounds() -> None:
    """Check the numerical inequalities for the integer rounding allowance."""
    angle = Fraction(3142, 1000)
    _check('Taylor remainder', angle**33 * UNIT < factorial(33))
    exp_upper = sum(angle**k / factorial(k) for k in range(33))
    exp_upper += angle**33 / factorial(33) / (1 - angle / 34)
    _check('Taylor propagation', exp_upper < 24)
    _check('Turn error', 4 * 3 * (DEPTH + 1) + 4 < 20000)
    _check('Phase error', 7 * 20000 + 2 + 32 * 24 + 1 < 200000)
    step_error = 3 * (200000 + 2) + 5 * 1080
    _check('Amplitude errors', (600 + DEPTH * step_error) * 10**8 < UNIT)
    charge = 2 * (DEPTH + LAST + 1)
    error = Fraction(1100 + charge, 10**8) + Fraction(3 * 2050 + 2, UNIT)
    _check('Final allowance', error < Fraction(1, 10000))
    _check('Accumulator widths', 24 * UNIT < 2**63 and 3300 * UNIT**2 < 2**127)


def main() -> None:
    """Compile the recurrence and check all cells and the final products."""
    _scalar_bounds()
    _arithmetic_bounds()
    source = Path(__file__).with_suffix('.cpp')
    with TemporaryDirectory() as directory:
        binary = Path(directory) / 'survivors'
        command = ['c++', '-O3', '-std=c++20', str(source), '-o', str(binary)]
        subprocess.run(command, check=True)  # noqa: S603 -- compile bundled verifier
        result = subprocess.run(  # noqa: S603 -- run temporary executable
            [str(binary)], check=True, stdout=subprocess.PIPE, text=True
        )
    print(result.stdout, end='')
    expected = [
        f'U {UNIT} p {P} tau {TAU} T {DEPTH} D {LAST}',
        'E(-1) in 1026 intervals, minimum 7604',
        'E(0) in 1026 intervals, minimum 20054',
        'S in 500 intervals, minimum 30524',
    ]
    _check(
        'Verifier constants, coverage and minima',
        result.stdout.splitlines() == expected,
    )
    forward = Fraction(30524 - 100 - 6700, 10**6) / Fraction(631, 1000)
    _check('Forward margin', forward > 0)
    for r, minimum, target in [(-1, 7604, 4), (0, 20054, 10)]:
        reverse = (Fraction(minimum - 100, 10**6) - Fraction(1, 10**9)) / 7
        _check(f'Product at {r}', forward * reverse > Fraction(target, 10**5))
    print('|G| > 0.00004 at r = -1 and |G| > 0.0001 at r = 0')


if __name__ == '__main__':
    main()
