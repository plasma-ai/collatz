"""Verify the product bound for distinct odd departures greater than one.

From the claim directory run uv run --no-sync python evidence/main.py.
Full mode needs the repository tools and a C++17 compiler with unsigned
128-bit integers. Set CXX to select a compiler. Allow several minutes.
The executable is built in a temporary directory. No input files are needed.

Full mode verifies the drop from [2^24, 2^39), all small odd inputs through
2^24, the grid through 2^512 and the rational bounds. With --quick only
the rational comparisons run, assuming the specified finite bounds.
"""

from __future__ import annotations

import os
import shlex
import subprocess
from array import array
from bisect import bisect_right
from fractions import Fraction
from itertools import accumulate
from math import factorial
from pathlib import Path
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

BASE = 2**39
LOW = 2**24
HORIZON = 512
MAX_DEPTH = 326
SCALE = 10**10
SUBTOTAL = 1445992578


def drop(chk: Checker) -> None:
    """Require a successful traversal of the lifted residue classes."""
    source = Path(__file__).resolve().parent / 'util' / 'drop.cpp'
    with TemporaryDirectory() as directory:
        binary = Path(directory) / 'drop'
        command = [
            *shlex.split(os.environ.get('CXX', 'c++')),
            '-O3',
            '-std=c++17',
            str(source),
            '-o',
            str(binary),
        ]
        subprocess.run(command, check=True)  # noqa: S603 -- compile the bundled verifier
        result = subprocess.run(  # noqa: S603 -- run the temporary binary just built
            [str(binary)], check=True, stdout=subprocess.PIPE, text=True
        )
        expected = '17221289 groups, 8817030838 checks, longest 560'
        print(result.stdout.strip(), flush=True)
        chk.check('Drop within 1030 steps', result.stdout.strip() == expected)


def small_products(chk: Checker) -> None:
    """Round up at the first descent to a smaller odd site."""
    scale = 1 << 32
    upper = array('Q', [scale])
    for x in range(3, LOW, 2):
        v = x
        steps = 0
        power = 1
        while v >= x:
            z = 3 * v + 1
            gap = (z & -z).bit_length() - 1
            v = z >> gap
            steps += gap
            power *= 3
            if steps > 4096:
                chk.check(f'Descent from {x} within 4096 steps', False)
                return
        num = (upper[v // 2] * v) << steps
        den = power * x
        upper.append((num + den - 1) // den)
    peak = max(upper)
    site = 2 * upper.index(peak) + 1
    print(
        'Odd product entries, maximum numerator, first site:',
        len(upper),
        peak,
        site,
        flush=True,
    )
    chk.check(
        'Complete low range', (len(upper), peak, site) == (8388608, 5382204534, 993)
    )
    chk.check('Low product comparison', 500 * peak < 627 * scale)


def histograms() -> list[list[int]]:
    """Check the duration recurrence at every unit through depth 15."""
    previous = bytearray([127, 0, 0])
    hist: list[list[int]] = [[]]
    for j in range(1, 16):
        period = 2 * 3**j
        modulus = 3 ** (j + 1)
        current = bytearray([127]) * modulus
        u = 1
        cost = 127
        for i in range(4 * j + period):
            u = (u + (u % 2) * modulus) // 2
            if u % 3 == 2:
                cost = min(cost, previous[((2 * u - 1) // 3) % len(previous)])
            cost += 1
            if i >= 4 * j:
                current[u] = cost
        counts = [0] * (4 * j + 1)
        for u in range(1, modulus):
            if u % 3 == 0:
                continue
            cost = current[2 * u % modulus]
            if u % 3 == 2:
                cost = min(cost, previous[((2 * u - 1) // 3) % len(previous)])
            if not j <= current[u] == 1 + cost <= 4 * j:
                raise ValueError(f'Inverse duration failed at depth {j}, residue {u}')
            counts[current[u]] += 1
        hist.append(counts)
        previous = current

    # The cumulative counts beyond depth 15 are upper bounds.
    size = HORIZON + 12
    cumulative = list(accumulate(counts + [0] * (size - len(counts))))
    for j in range(16, MAX_DEPTH + 1):
        bound = 2 * 3**j
        cumulative = [0] + [min(value, bound) for value in accumulate(cumulative[:-1])]
        hist.append([0] + [b - a for a, b in zip(cumulative, cumulative[1:])])
    return hist


def grid(hist: list[list[int]]) -> int:
    """Sum upper rectangles using earlier endpoint counts."""
    points = [i << k for k in range(39 - 5, HORIZON - 5) for i in range(32, 64)]
    points.append(1 << HORIZON)
    powers = [3**j for j in range(MAX_DEPTH + 1)]
    bounds = [0]
    subtotal = 0
    for i, x in enumerate(points[1:], 1):
        m = x.bit_length() - 1
        depth = bisect_right(powers, 1 << m) - 1
        w = (x - BASE) // 3 + 1
        for j in range(depth - 6, depth + 1):
            top = 16385 * x * powers[j]
            denom = 6 * 16384 * powers[j]
            for gap in (14, 20, 26, 32, 38, 45, 52, 59, 67, 76, 86, 96):
                index = max(0, i - gap)
                if bounds[index] + j >= w:
                    continue
                bottom = 16384 * points[index]
                cost = bounds[index] + j
                for h in range(j, len(hist[j])):
                    numerator = top - (bottom << h)
                    if numerator <= 0 or cost >= w:
                        break
                    cost += hist[j][h] * (1 + (numerator - 1) // (denom << h))
                else:
                    if top > bottom << len(hist[j]):
                        raise ValueError(
                            f'Insufficient duration range at depth {j}, point {i}'
                        )
                w = min(w, cost)
        bounds.append(w)
        left = points[i - 1]
        subtotal += (SCALE * w * (x - left) + 3 * x * left - 1) // (3 * x * left)
    return subtotal


def scalar_bounds(chk: Checker) -> None:
    """Verify every comparison with rational arithmetic."""
    chk.check(
        'Finite image factor',
        (1 + Fraction(1, 3 * BASE)) ** MAX_DEPTH < 1 + Fraction(1, 16384),
    )
    rho = Fraction(42, 43)
    chk.check('Small odd counts', (3 + Fraction(1, BASE)) ** 39 < (2 * rho) ** 64)
    chk.check('Large odd counts', Fraction(5, 4) ** 64 < rho**64 * Fraction(3, 2) ** 39)
    chk.check('Discarded final sites', Fraction(514, 3 * 2**512) < rho**512)
    chk.check('Number of drops', 19**203 * BASE < 20**203 * LOW)
    chk.check('Odd count per drop', 19 * 2**1030 < 20 * 3**650)
    high = Fraction(SUBTOTAL, SCALE) + 29 * rho**512 + Fraction(1, 3 * BASE)
    middle = Fraction(649 * 21, 3 * LOW)
    u = Fraction(1451, 10000)
    chk.check('Logarithmic bound before the low range', high + middle < u)
    bound = sum(u**i / factorial(i) for i in range(5)) + u**5 / (120 * (1 - u / 6))
    chk.check('Full product', Fraction(627, 500) * bound < Fraction(29, 20))


def main() -> int:
    """Run the full evidence unless a partial check was requested."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    if args.quick:
        print(
            'Partial check only. Assuming the drop, grid and low product bounds.',
            flush=True,
        )
    else:
        drop(chk)
        small_products(chk)
        hist = histograms()
        chk.check('Depth one', hist[1] == [0, 2, 2, 1, 1])
        value = grid(hist)
        print('Integral subtotal numerator:', value, flush=True)
        chk.check('Grid through 2^512', value == SUBTOTAL)
    scalar_bounds(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
