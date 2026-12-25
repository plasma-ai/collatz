"""Check the three positive weights of L15045 and their power bounds.

Run uv run --no-sync python wiki/theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/evidence/main.py
from the repository root. Both modes use integer cell arithmetic and
python-flint balls on all 262144 pieces in a few seconds. This checks
the finite inequalities, not the reduction from legal words.
"""

from __future__ import annotations

from functools import cache
from pathlib import Path

from flint import arb, ctx

from tools import Checker, evidence_parser

# Shift, number of cells, numerator of rho, prefactor and reciprocal exponent.
ROWS = (
    (1, 8192, 97245995, '0.9846', '148.93'),
    (6, 4096, 91648839, '0.8310', '47.70'),
    (3, 4096, 82616036, '0.5232', '21.78'),
)


def check_weight(checker: Checker, shift: int, size: int, numerator: int, cap: str, power: str) -> None:
    """Split each image where either step function can change."""
    path = Path(__file__).parent / 'assets' / f'weights_{shift}.txt'
    weights = [int(v) for v in path.read_text().splitlines()]
    if not checker.check(f'positive weight {shift}', len(weights) == size and min(weights) > 0):
        return
    rho = arb(numerator) / 10**8
    pi = arb.pi()

    @cache
    def cosine_and_slope(point: int) -> tuple[arb, arb]:
        # In units of 1/(16 M) the only interior zero would be 8 M.
        if point == 8 * size:
            raise ArithmeticError('midpoint on a cut')
        angle = pi * point / (16 * size)
        sign = 1 if point < 8 * size else -1
        return sign * angle.cos(), -sign * pi * angle.sin()

    pieces = 0
    for cell, weight in enumerate(weights):
        for digit in range(8):
            left = 9 * cell + digit * size
            stop = left + 9
            while left < stop:
                right = min(stop, (left // 8 + 1) * 8)
                first = left // 8 % size
                second = (first + shift * (size // 8)) % size
                mid = (left + right) % (16 * size)
                c0, d0 = cosine_and_slope(mid)
                c1, d1 = cosine_and_slope((mid + 2 * shift * size) % (16 * size))
                value = weights[first] * c0 + weights[second] * c1
                slope = weights[first] * d0 + weights[second] * d1
                upper = value + abs(slope) * (right - left) / (16 * size)
                if not upper < 2 * rho * weight:
                    checker.check(f'shift {shift}, cell {cell}, digit {digit}, left {left}', False)
                    return
                left = right
                pieces += 1
    checker.check(f'shift {shift}, all {pieces} pieces', pieces == 16 * size)
    initial = (-shift) % 8
    first_cosine = abs((pi * initial / 8).cos())
    factor = first_cosine * weights[initial * size // 8] / min(weights)
    checker.check(f'shift {shift}, prefactor', factor < arb(cap) * rho * rho.sqrt())
    checker.check(f'shift {shift}, decay', 6 * arb(2).log() < -arb(power) * rho.log())


def main() -> int:
    """Every mode checks all three representatives and the short base case."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    ctx.dps = 40
    for row in ROWS:
        check_weight(checker, *row)
    bound = arb('0.9846') * arb(8) ** (-1 / arb('148.93'))
    checker.check('length two', (arb.pi() / 8).cos() < bound)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
