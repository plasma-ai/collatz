"""Multi-window counts and Syracuse flatness for the occupation page.

Run from the repository root with uv run --no-sync python and this path;
--quick stops at N = 18 and N = 16. Uses numpy integer arrays, exact
fractions and tools.Checker, and writes no files; the default run takes
about twenty seconds. Part 1: for N >= 8 and k = 1..4 it counts F_k(N),
the starts x in [2^(N-1), 2^N) with T^(kN)(x) >= 2^N/3, and prints
log_2 F_k(N)/N. Part 2: for N in {16, 20, 24} and j in {4, 8} it prints
the flatness ratio of condition (E), the largest count of weight-w words
v of length N with y_v + e 3^w in one class mod 2^j, divided by
C(N, w)/2^j + 1, over e in {0, 1} and the weights (E) quantifies. Both
parts are recounted with plain integers at small N and pinned. Calibration
only: finite counts prove neither link the page states.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, log2

import numpy as np

from tools import Checker, evidence_parser

# exact counts F_1..F_4 at the witness lengths, recorded from this driver
PINS = {
    12: (706, 282, 208, 186),
    16: (7435, 3446, 1687, 937),
    20: (112159, 39590, 15557, 7046),
    24: (1289715, 462275, 177119, 63197),
}

# exact flatness ratios at the witness (N, j), recorded from this driver
FLAT_PINS = {
    (16, 4): Fraction(3, 2),
    (16, 8): Fraction(112, 51),
    (20, 4): Fraction(152, 103),
    (20, 8): Fraction(512, 223),
    (24, 4): Fraction(88, 73),
    (24, 8): Fraction(320, 133),
}


def counts_array(length: int, windows: int) -> tuple[list[int], int]:
    """F_1..F_windows at this length and the largest value reached."""
    values = np.arange(2 ** (length - 1), 2**length, dtype=np.uint64)
    result = []
    peak = 0
    for _ in range(windows):
        for _ in range(length):
            mask = (values & 1).astype(bool)
            halved = values >> 1
            halved[mask] = (3 * values[mask] + 1) >> 1
            values = halved
            peak = max(peak, int(values.max()))
        result.append(int((3 * values >= 2**length).sum()))
    return result, peak


def counts_plain(length: int, windows: int) -> list[int]:
    """The same counts with Python integers, one start at a time."""
    result = [0] * windows
    for x in range(2 ** (length - 1), 2**length):
        for k in range(windows):
            for _ in range(length):
                x = (3 * x + 1) >> 1 if x & 1 else x >> 1
            result[k] += 3 * x >= 2**length
    return result


def weights_in_range(length: int, depth: int) -> list[int]:
    """The weights w that condition (E) quantifies: 3^(w+j+2) > 2^(N+j)."""
    return [
        w for w in range(length + 1) if 3 ** (w + depth + 2) > 2 ** (length + depth)
    ]


def flatness_array(length: int, depth: int) -> Fraction:
    """Largest flatness ratio of (E) at this (N, j), vectorized."""
    starts = np.arange(0, 2**length, dtype=np.uint64)
    values = starts.copy()
    odd = np.zeros(values.size, dtype=np.int64)
    for _ in range(length):
        mask = (values & 1).astype(bool)
        odd += mask
        halved = values >> 1
        halved[mask] = (3 * values[mask] + 1) >> 1
        values = halved
    low = (values & (2**depth - 1)).astype(np.int64)
    worst = Fraction(0)
    for w in weights_in_range(length, depth):
        chosen = low[odd == w]
        for e in (0, 1):
            shifted = (chosen + e * (3**w % 2**depth)) % 2**depth
            top = int(np.bincount(shifted, minlength=2**depth).max())
            worst = max(worst, Fraction(top * 2**depth, comb(length, w) + 2**depth))
    return worst


def flatness_plain(length: int, depth: int) -> Fraction:
    """The same ratio with Python integers, one class at a time."""
    tally: dict[tuple[int, int, int], int] = {}
    for x in range(2**length):
        value, odd = x, 0
        for _ in range(length):
            if value & 1:
                odd += 1
                value = (3 * value + 1) >> 1
            else:
                value >>= 1
        for e in (0, 1):
            key = (odd, e, (value + e * 3**odd) % 2**depth)
            tally[key] = tally.get(key, 0) + 1
    allowed = set(weights_in_range(length, depth))
    return max(
        Fraction(count * 2**depth, comb(length, w) + 2**depth)
        for (w, _, _), count in tally.items()
        if w in allowed
    )


def main() -> int:
    """Print the exponent table and check the recount and the pins."""
    args = evidence_parser(__doc__).parse_args()
    checks = Checker()
    top = 18 if args.quick else 24
    table = {}
    peak = 0
    print('  N   log2(F_k)/N for k = 1..4')
    for length in range(8, top + 1):
        table[length], reached = counts_array(length, 4)
        peak = max(peak, reached)
        exponents = '  '.join(f'{log2(c) / length:.3f}' for c in table[length])
        print(f'  {length:2d}  {exponents}')
    checks.check(
        'every value stays below 2^62, so 3x+1 never overflows uint64',
        peak < 2**62,
        f'peak {peak}',
    )
    checks.check(
        'vectorized and plain-integer counts agree for N <= 12',
        all(table[n] == counts_plain(n, 4) for n in range(8, 13)),
    )
    checks.check(
        'pinned witness rows reproduce',
        all(table[n] == list(PINS[n]) for n in PINS if n <= top),
    )
    checks.check(
        'every count is positive, so every exponent is defined',
        all(c > 0 for row in table.values() for c in row),
    )
    flat = {}
    print('  N   j   flatness ratio of (E)')
    for length in (16, 20, 24) if not args.quick else (16,):
        for depth in (4, 8):
            flat[length, depth] = flatness_array(length, depth)
            print(f'  {length:2d}  {depth}   {float(flat[length, depth]):.3f}')
    checks.check(
        'vectorized and plain-integer flatness agree at N = 12',
        all(flatness_array(12, j) == flatness_plain(12, j) for j in (2, 4)),
    )
    checks.check(
        'pinned flatness ratios reproduce',
        all(flat[key] == FLAT_PINS[key] for key in flat),
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
