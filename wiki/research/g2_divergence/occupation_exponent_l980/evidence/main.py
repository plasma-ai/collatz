"""Multi-window counts, Syracuse flatness and the tilted mass for the page.

Run from the repository root with uv run --no-sync python and this path;
--quick stops at N = 18, N = 16 and level 16. Uses numpy arrays, exact
fractions, mpmath interval arithmetic and tools.Checker, and writes no
files; the default run takes about twenty seconds. Part 1: for N >= 8 and
k = 1..4 it counts F_k(N), the starts x in [2^(N-1), 2^N) with
T^(kN)(x) >= 2^N/3, and prints log_2 F_k(N)/N. Part 2: for N in
{16, 20, 24} and j in {4, 8} it prints the flatness ratio of condition
(E), the largest count of weight-w words v of length N with y_v + e 3^w in
one class mod 2^j, divided by C(N, w)/2^j + 1, over e in {0, 1} and the
weights (E) quantifies. Part 3: for N in {12, 16, 20, 22} it computes the
tilted mass Psi(N+1, N+j) of Step 3a in interval arithmetic from exact
weight counts, checks Step 3a's bound against exact counts of
G_(N+j)(V, V/3), and prints 2^(j-1) Psi(N+1, N+j). Part 4: it computes the
Fourier coefficients m_l(u) of the tilted measure mu_theta at levels
l <= 20, checks Parseval's identity, the duality of Step 3b at levels 8
and 12 and the recursion on the frequencies 3^k/2^l, and prints the level
maxima, where they sit and the maxima over numerators up to 2^(l/2).
Parts 1-2 are recounted with plain integers at small N and pinned.
Calibration only: finite counts prove none of the links the page states.
"""

from __future__ import annotations

import cmath
from fractions import Fraction
from math import comb, log, log2

import numpy as np
from mpmath import iv

from tools import Checker, evidence_parser

THETA = log(2) / log(3)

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


def step(values: np.ndarray, odd: np.ndarray) -> np.ndarray:
    """One step of T on a uint64 array, adding the odd steps to ``odd``."""
    mask = (values & 1).astype(bool)
    odd += mask
    halved = values >> 1
    halved[mask] = (3 * values[mask] + 1) >> 1
    return halved


def weight_tables(
    length: int, depths: list[int]
) -> tuple[dict[int, list[int]], dict[tuple[int, int], int]]:
    """Counts of O_(N+j) over [0, 2^(N+1)) and #G_(N+j)(V, V/3) at three V."""
    values = np.arange(0, 2 ** (length + 1), dtype=np.uint64)
    odd = np.zeros(values.size, dtype=np.int64)
    tops = (2**length, 3 * 2 ** (length - 1), 2 ** (length + 1) - 1)
    tables: dict[int, list[int]] = {}
    exceptional: dict[tuple[int, int], int] = {}
    for count in range(1, length + max(depths) + 1):
        values = step(values, odd)
        depth = count - length
        if depth in depths:
            tables[depth] = np.bincount(odd, minlength=count + 1).tolist()
            for top in tops:
                exceptional[depth, top] = int((3 * values[1 : top + 1] >= top).sum())
    return tables, exceptional


def tilted_mass(table: list[int], total: int) -> iv.mpf:
    """Psi: the sum of count(O) theta^O (1 - theta)^(total - O), as an interval."""
    theta = iv.log(2) / iv.log(3)
    mass = iv.mpf(0)
    for weight, count in enumerate(table):
        if count:
            mass += count * theta**weight * (1 - theta) ** (total - weight)
    return mass


def level_spectrum(level: int) -> np.ndarray:
    """m(u) = sum over x mod 2^level of mu_theta(x) e(u x/2^level), all u."""
    values = np.arange(2**level, dtype=np.uint64)
    odd = np.zeros(values.size, dtype=np.int64)
    for _ in range(level):
        values = step(values, odd)
    mass = THETA**odd * (1 - THETA) ** (level - odd)
    return np.fft.ifft(mass) * 2**level


def coefficient(spectrum: np.ndarray, top: int, level: int, u: int) -> complex:
    """m_level(u) read from the spectrum at the finer level ``top``."""
    return complex(spectrum[(u % 2**level) * 2 ** (top - level)])


def dual_coefficient(level: int, u: int) -> tuple[complex, bool]:
    """Step 3b's dual sum for m_level(u), and whether 0 <= c/(3^K 2^l) < 2^-K."""
    total = 0j
    bounded = True
    for x in range(2**level):
        value, weight = x, 0
        for _ in range(level):
            if value & 1:
                weight += 1
                value = (3 * value + 1) >> 1
            else:
                value >>= 1
        offset = 2**level * value - 3**weight * x
        bounded &= 0 <= offset * 2**weight < 3**weight * 2**level
        phase = Fraction(u * value % 3**weight, 3**weight) - Fraction(
            u * offset, 3**weight * 2**level
        )
        mass = THETA**weight * (1 - THETA) ** (level - weight)
        total += mass * cmath.exp(2j * cmath.pi * float(phase))
    return total, bounded


def main() -> int:
    """Print the exponent table and check the recount and the pins."""
    args = evidence_parser(__doc__).parse_args()
    checks = Checker()

    # Part 1: multi-window counts F_k(N), their plain-integer recount and pins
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

    # Part 2: flatness ratios of condition (E), their plain-integer recount and pins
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

    # Part 3: the tilted mass Psi(N+1, N+j) and Step 3a's bound
    iv.dps = 40
    theta = iv.log(2) / iv.log(3)
    h = -(theta * iv.log(theta) + (1 - theta) * iv.log(1 - theta)) / iv.log(2)
    z = theta / (1 - theta)
    bound_holds = terras = below_fair = True
    print(
        '  N   2^(j-1) Psi(N+1, N+j) for j = 2, 4, ..., N/2   least over 2 <= j <= N/2'
    )
    for length in (12, 16, 20, 22) if not args.quick else (12, 16):
        depths = list(range(0, length // 2 + 1))
        tables, exceptional = weight_tables(length, depths)
        row = []
        least = 1.0
        for depth in depths:
            mass = tilted_mass(tables[depth], length + depth)
            if depth <= 1:
                # M <= L: Terras's bijection gives Psi(L, M) = 2^(L - M)
                terras &= mass.a <= 2 ** (1 - depth) <= mass.b
                continue
            scaled = mass * 2 ** (depth - 1)
            below_fair &= scaled.a > (iv.mpf(49) / 50).b and scaled.b < 1
            least = min(least, float(scaled.a))
            rhs = z**2 * iv.exp(h * (length + depth) * iv.log(2)) * mass
            for top in (2**length, 3 * 2 ** (length - 1), 2 ** (length + 1) - 1):
                bound_holds &= exceptional[depth, top] <= rhs.a
            if depth % 2 == 0:
                row.append(f'{float(scaled.mid):.5f}')
        print(f'  {length:2d}  ' + '  '.join(row) + f'   {least:.5f}')
    checks.check('Psi(L, M) = 2^(L-M) for M <= L, by Terras', terras)
    checks.check(
        'Step 3a: #G_(N+j)(V, V/3) <= z^2 2^(h(N+j)) Psi(N+1, N+j) at every '
        'computed N, j <= N/2 and V in {2^N, 3 2^(N-1), 2^(N+1) - 1}',
        bound_holds,
    )
    checks.check(
        'every computed 2^(j-1) Psi(N+1, N+j) with j >= 2 lies in (0.98, 1), '
        'so (E_theta) holds there with K = 1',
        below_fair,
    )
    values = np.arange(2**9, dtype=np.uint64)
    odd = np.zeros(values.size, dtype=np.int64)
    for _ in range(36):
        values = step(values, odd)
    long_ratio = tilted_mass(np.bincount(odd, minlength=37).tolist(), 36) * 2**27
    checks.check(
        'CONTROL 2^(M-L) Psi(L, M) exceeds 2.2 at L = 9, M = 36: the deficit is '
        'not a law at long horizons',
        long_ratio.a > (iv.mpf(11) / 5).b,
    )

    # Part 4: Fourier coefficients of mu_theta, duality and resonances
    top = 20 if not args.quick else 16
    spectrum = level_spectrum(top)
    square = THETA**2 + (1 - THETA) ** 2
    parseval = recursion = True
    for level in range(1, top + 1):
        odd_u = np.arange(1, 2**level, 2) * 2 ** (top - level)
        energy = float((np.abs(spectrum[odd_u]) ** 2).sum())
        exact = 2 ** (level - 1) * square ** (level - 1) * (2 * THETA - 1) ** 2
        parseval &= abs(energy - exact) <= 1e-9 * exact
        power = 3
        while power < 2 ** (level - 1):
            lower = 2 ** (level - 1)
            shift = cmath.exp(-2j * cmath.pi * (power // 3 % 2**level) / 2**level)
            # m_l(3^k) = (1 - theta) m_(l-1)(3^k) + theta e(-3^(k-1)/2^l) m_(l-1)(3^(k-1))
            predicted = (1 - THETA) * coefficient(
                spectrum, top, level - 1, power % lower
            ) + THETA * shift * coefficient(spectrum, top, level - 1, power // 3)
            recursion &= (
                abs(coefficient(spectrum, top, level, power) - predicted) < 1e-12
            )
            power *= 3
    checks.check(
        'Parseval: sum over odd u of |m_l(u)|^2 = 2^(l-1) s^(l-1) (2 theta - 1)^2, '
        f'l <= {top}',
        parseval,
    )
    checks.check(
        f'the recursion on the frequencies 3^k/2^l holds for l <= {top}', recursion
    )
    duality = offsets = True
    for level in (8, 12) if not args.quick else (8,):
        for u in (1, 5, 3**3, -(3**4), 2**level // 3 | 1):
            dual, bounded = dual_coefficient(level, u)
            duality &= abs(dual - coefficient(spectrum, top, level, u)) < 1e-12
            offsets &= bounded
    checks.check('Step 3b duality: direct and dual sums agree', duality)
    checks.check('0 <= c_v/(3^|v| 2^l) < 2^(-|v|) for every word', offsets)
    resonant = scaled_in_range = True
    print('  l   max|m_l|   at u     l*max   max over |u| <= 2^(l/2)')
    for level in range(8, top + 1):
        odd_u = np.arange(1, 2**level, 2)
        sizes = np.abs(spectrum[odd_u * 2 ** (top - level)])
        where = int(odd_u[int(np.argmax(sizes))])
        signed = where if where < 2 ** (level - 1) else where - 2**level
        power = 1
        while power < abs(signed):
            power *= 3
        resonant &= power == abs(signed)
        scaled_in_range &= 0.5 < level * sizes.max() < 0.75
        small = odd_u[
            (odd_u <= 2 ** (level / 2)) | (odd_u >= 2**level - 2 ** (level / 2))
        ]
        small_max = float(np.abs(spectrum[small * 2 ** (top - level)]).max())
        print(
            f'  {level:2d}  {sizes.max():.4f}  {signed:7d}  {level * sizes.max():.3f}'
            f'   {small_max:.4f}'
        )
    checks.check(
        f'at every level 8..{top} the largest coefficient sits at u = +-3^k', resonant
    )
    checks.check(
        f'l max|m_l| stays in (0.5, 0.75) for 8 <= l <= {top}: no geometric decay',
        scaled_in_range,
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
