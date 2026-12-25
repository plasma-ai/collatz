"""Check entry for the real map with python3 -I -B entry.py.

The grid in entry.cpp uses C++17, signed 128-bit integers and little-endian
words. The calculation needs six workers, about 1 GiB and no external data.
The proof gives the crossing bound, the tail estimate and the grid rules.
"""

from __future__ import annotations

import subprocess
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from math import ceil, comb
from pathlib import Path
from tempfile import TemporaryDirectory

SCALE = 10**12
LIMIT = 4 * 3**21
PARTS = 24
PIECES = 492_276


def _log_upper(left: Fraction, width: Fraction) -> int:
    """Round up the cubic majorant of log(1+width/left) in trillionths."""
    x = Fraction(width, left)
    return ceil(SCALE * (x - x**2 / 2 + x**3 / 3))


def _reflected(left: Fraction, mass: Fraction) -> int:
    """Move equal masses to both outside endpoints of a unit interval."""
    return _log_upper(left, mass) + _log_upper(left + 1 - mass, mass)


def _crossing(m: int) -> int:
    """Bound the unnormalized integral for A=4*3**m and B=9*A."""
    n = 3 ** (m + 2)
    k = n.bit_length() - 1
    v = Fraction(2 * n, 2**k)
    if not 2 <= v < 4:
        raise ArithmeticError('Invalid split')
    q = Fraction(sum(comb(k + 1, j) for j in range(m + 2, k + 2)), 2 ** (k + 2))
    p = q + Fraction(comb(k + 1, m + 1), 2 ** (k + 3))
    total = 0
    for left in (Fraction(2), Fraction(3)):
        if v <= left:
            total += _reflected(left, q)
        elif v <= left + Fraction(1, 2):
            total += _reflected(left, q) + _log_upper(left, min(v - left, p - q))
        else:
            total += _reflected(left, p)
    return total


def _grid(binary: Path, limit: int) -> int:
    """Run the disjoint pieces, validating endpoints and total byte count."""

    def part(i: int) -> tuple[int, int]:
        low = PIECES * i // PARTS
        high = PIECES * (i + 1) // PARTS
        args = [str(binary), '--part', str(low), str(high), str(limit)]
        result = subprocess.run(  # noqa: S603 -- run the temporary verifier
            args, capture_output=True, text=True
        )
        if result.returncode:
            detail = result.stderr.strip()
            raise RuntimeError(
                f'Grid part {i} failed (exit {result.returncode}): {detail!r}'
            )
        start, stop, threshold, cost, size = map(int, result.stdout.split())
        if (start, stop, threshold) != (low, high, limit) or cost < 0 or size <= 0:
            raise ArithmeticError(f'Invalid grid output in part {i}')
        return cost, size

    total = length = 0
    with ThreadPoolExecutor(max_workers=6) as pool:
        for i, (cost, size) in enumerate(pool.map(part, range(PARTS))):
            total += cost
            length += size
            print('Piece', i, 'cost', cost, 'bytes', size, flush=True)
    if length != 8 * limit:
        raise ArithmeticError('Incomplete grid coverage')
    return total


def main() -> None:
    """Check both sides of the bound on the fraction entering the interval."""
    total = sum(_crossing(m) for m in range(21, 401, 2))
    print('Crossing integral numerator over 10^12', total, flush=True)
    if total != 642_051_436_408:
        raise ArithmeticError('The rounded crossing sum differs from the paper.')
    if Fraction(1000 * total, 693 * SCALE) + Fraction(1, 10**7) >= Fraction(
        9265, 10000
    ):
        raise ArithmeticError(
            'The crossing bound including the tail must be below 0.9265.'
        )

    source = Path(__file__).with_suffix('.cpp')
    with TemporaryDirectory() as directory:
        binary = Path(directory) / 'entry'
        command = ['c++', '-O3', '-std=c++17', str(source), '-o', str(binary)]
        subprocess.run(command, check=True)  # noqa: S603 -- compile the bundled verifier
        missing = _grid(binary, LIMIT)
    print('Unmarked mass numerator', missing)
    if missing != 115_074_653_311_940_588:
        raise ArithmeticError('The grid cost differs from the paper.')
    if 1_000_000 * missing >= 73 * 8 * (1 << 58) * 693:
        raise ArithmeticError('The certified proportion must exceed 0.927.')
    print('Upper bound below 0.9265, certified proportion above 0.927.')


if __name__ == '__main__':
    main()
