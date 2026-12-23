"""Check twelve effective Mahler counts for real A >= 0 and X >= 1.

Run uv run --no-sync python main.py from this evidence directory. Allow
a few seconds. The quick run omits the 470680 energy inequalities at 3/2.
Both use integers and fractions, the standard library and the repository
harness. The finite checks cover the carry bounds, energy witnesses,
placement hypotheses, exponent savings and constants for both height
ranges. Coding, Fourier sampling and the reduction to these checks are
paper arguments.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import ceil, floor, gcd
from pathlib import Path
from struct import unpack
from typing import NamedTuple
from zlib import decompress

from tools import Checker, evidence_parser


class Row(NamedTuple):
    """One base, its energy certificate and the claimed count parameters."""

    p: int
    q: int
    j: int
    cutoff: int
    rate: int  # 10**8 times Lambda
    minimum: int
    weight: int  # W
    root: int  # R
    c: int  # 10**6 times c
    delta: int  # 10**7 times delta
    limit: int  # C


ROWS = (
    Row(3, 2, 3, 14, 484567770, 3026483, 3305, 1233, 75109, 72488, 180000),
    Row(4, 3, 2, 16, 191382476, 15169751, 660, 643, 118621, 59302, 90000),
    Row(5, 4, 2, 16, 164430693, 307694556, 33, 181, 75264, 31844, 340000),
    Row(5, 3, 2, 12, 342475345, 47844238, 210, 316, 200645, 39848, 20000),
    Row(7, 4, 2, 12, 394145681, 163316358, 62, 196, 176464, 36905, 10000),
    Row(6, 5, 2, 16, 152932678, 334193252, 30, 208, 53899, 15263, 1720000),
    Row(7, 5, 2, 14, 217740857, 87048494, 115, 331, 96212, 39786, 110000),
    Row(8, 5, 2, 14, 306493642, 959499652, 11, 95, 131188, 48176, 20000),
    Row(9, 5, 2, 12, 429703475, 354158148, 29, 149, 161062, 33267, 10000),
    Row(9, 4, 3, 8, 3271848220, 18848226, 531, 652, 75109, 15783, 30000),
    Row(11, 5, 3, 8, 2937375542, 1534904, 6516, 2547, 58242, 21364, 120000),
    Row(12, 5, 3, 8, 4454389177, 55270282, 181, 428, 67748, 14265, 20000),
)


def graph(row: Row) -> list[list[int]]:
    """Read digits of the expansion of one, then compute all suffix matches."""
    digits = ()
    remainder = 1
    for i in range(1, row.cutoff + 1):
        digit, remainder = divmod(row.p * remainder, row.q**i)
        digits += (digit,)

    edges = []
    for state, digit in enumerate(digits):
        targets = []
        for choice in range(digit + 1):
            word = (*digits[:state], choice)
            targets.append(
                max(
                    i
                    for i in range(min(len(word) + 1, row.cutoff))
                    if word[len(word) - i :] == digits[:i]
                )
            )
        edges.append(targets)
    return edges


def energy(checker: Checker, row: Row, quick: bool) -> None:
    """Verify the ordered digit sums on every symmetry class of carry states."""
    p, q, j, m = row.p, row.q, row.j, row.cutoff
    digit = p // q
    radius = int(j * digit >= p)
    checker.check('backward carry bound', q * radius + j * digit < p * (radius + 1))
    tag, kind = {(2, 0): ('e4', 1), (3, 0): ('e6z', 2), (3, 1): ('e6c', 3)}[j, radius]
    states = list(combinations_with_replacement(range(m), j))
    n = len(states)
    split = n * (n + 1) // 2
    size = split + radius * n * n

    name = f'{tag}_{p}_{q}_M{m}.bin.z'
    raw = decompress((Path(__file__).parent / 'assets' / name).read_bytes())
    header = unpack('<8s7Q', raw[:64])
    vector = unpack(f'<{size}Q', raw[64:])
    checker.check(name, header == (b'MHLEFF01', kind, p, q, m, row.rate, 10**8, size))
    checker.check('positive vector', min(vector) > 0)
    minimum = min(vector[:split])
    checker.check('zero carry minimum', minimum == row.minimum)
    checker.check(
        'initial coordinate', vector[0] == (10000305700 if radius else 10**10)
    )
    checker.check(
        'energy prefactor',
        (row.weight - 1) * minimum < vector[0] <= row.weight * minimum,
    )
    if quick and radius:
        print(f'Quick mode omits the {size} energy inequalities at {p}/{q}.')
        return

    # Keep ordered choices with their multiplicities. Sort only the target tuple.
    edges = graph(row)
    index = {state: i for i, state in enumerate(states)}
    moves = []
    for state in states:
        choices = []
        for choice in product(*(enumerate(edges[s]) for s in state)):
            digits, targets = zip(*choice, strict=True)
            choices.append((sum(digits), index[tuple(sorted(targets))]))
        moves.append(choices)

    # Store zero carry on the upper triangle and negate a carry by swapping sides.
    def zero(a: int, b: int) -> int:
        if a > b:
            a, b = b, a
        return vector[a * (2 * n - a - 1) // 2 + b]

    checked = failed = 0
    for carry in range(radius + 1):
        for u in range(n):
            for v in range(u if carry == 0 else 0, n):
                total = 0
                for left, a in moves[u]:
                    for right, b in moves[v]:
                        scaled = p * carry - left + right
                        if scaled == 0:
                            total += zero(a, b)
                        elif radius and scaled == q:
                            total += vector[split + n * a + b]
                        elif radius and scaled == -q:
                            total += vector[split + n * b + a]
                bound = zero(u, v) if carry == 0 else vector[split + n * u + v]
                failed += int(10**8 * total > row.rate * bound)
                checked += 1
    checker.check(f'{size} energy rows', checked == size and failed == 0, str(failed))


def logs(x: Fraction) -> tuple[Fraction, Fraction]:
    """Enclose ln x for x >= 1 after reducing to [1,2] by powers of two."""
    scale = 10**20
    power = 0
    while x > 2:
        power += 1
        x /= 2

    lower = upper = Fraction()
    for factor, z in ((power, Fraction(1, 3)), (1, (x - 1) / (x + 1))):
        partial = sum((2 * z**i / i for i in range(1, 51, 2)), Fraction())
        lower += factor * partial
        upper += factor * (partial + 2 * z**51 / (51 * (1 - z**2)))
    return Fraction(floor(scale * lower), scale), Fraction(ceil(scale * upper), scale)


def bounds(checker: Checker, row: Row) -> None:
    """Check the uniform estimates by enclosing each logarithmic expression."""
    p, q, j = row.p, row.q, row.j
    beta = Fraction(p, q)
    b = Fraction(p, p - q)
    c = Fraction(row.c, 10**6)
    delta = Fraction(row.delta, 10**7)
    height = ceil(4 / c)
    lp, up = logs(Fraction(p))
    lq, uq = logs(Fraction(q))
    l2, u2 = logs(Fraction(2))
    ll, ul = logs(Fraction(row.rate, 10**8))
    alpha_lo, alpha_hi = lp / uq, up / lq
    theta_lo, theta_hi = alpha_lo - 1, alpha_hi - 1
    rho_lo, rho_hi = 1 - uq / lp, 1 - lq / up
    w_lo, w_hi = rho_lo ** (j - 1), rho_hi ** (j - 1)
    factor_lo = 2 - (1 + rho_hi) * w_hi
    factor_hi = 2 - (1 + rho_lo) * w_lo

    # M = floor(c h) - 2 gives h w - M factor >= h (w - c factor) + 2 factor.
    checker.check('placement slope', 0 < c * factor_hi < w_lo)
    checker.check(
        'placement intercept',
        2 * factor_lo > (alpha_hi - theta_lo * w_lo) * (1 + u2 / lp),
    )
    first = floor(c * height) - 2
    checker.check(
        f'initial sizes at H = {height}',
        height >= 20 and first >= 2 and q**height >= 4 * (p + q) and 2 * q**first > p,
    )

    e_lo = j * theta_lo - ul / (2 * lq)
    e_hi = j * theta_hi - ll / (2 * uq)
    g_lo = e_lo / alpha_hi - theta_hi / 2
    g_hi = e_hi / alpha_lo - theta_lo / 2
    checker.check(
        'two exponent savings',
        e_lo > 0 and 0 < delta < theta_lo and delta < c * g_lo and g_hi < 1 - theta_hi,
    )
    checker.check(
        'rounding loss',
        3 * g_hi * uq < Fraction(3, 10) * l2 and 2**3 * 4**10 < 5**10,
    )
    checker.check(
        f'0 <= h < {height}',
        delta * height * uq < l2 and row.limit >= 1 + 2 * b * beta,
    )

    pi_upper = Fraction(22, 7)
    sampling = 4 * (p + q) + 2 * pi_upper * j * p
    checker.check(
        'sampling factor', row.root > 0 and row.root**2 >= 2 * b * row.weight * sampling
    )
    zero = b ** (2 * j + 1) * Fraction(q**2, p) ** 3
    nonzero = Fraction(5, 4) * b**j * row.root
    checker.check(
        f'large heights, C = {row.limit}',
        pi_upper**2 < 10 and row.limit >= 1 + Fraction(5, 2) * beta * (zero + nonzero),
    )


def main() -> int:
    """Check the twelve bases and return a nonzero exit on a failed obligation."""
    args = evidence_parser('Check twelve effective Mahler counts.').parse_args()
    checker = Checker()
    checker.check(
        'twelve distinct bases', len(ROWS) == len({(r.p, r.q) for r in ROWS}) == 12
    )
    for row in ROWS:
        p, q = row.p, row.q
        checker.check(
            f'base {p}/{q}',
            2 <= q < p < q**2
            and gcd(p, q) == 1
            and p // q <= p - q
            and row.j >= 2
            and row.rate > 10**8,
        )
        energy(checker, row, args.quick)
        bounds(checker, row)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
