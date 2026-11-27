"""Check the complete integer remainder and constants for L2443.

Run from the repository root with uv run --no-sync python -O and this path.
Default and --quick perform the same full check in a few seconds. Arithmetic
is integer or exact rational. L2921 is a declared premise, not independently
reverified here. No cached output, private paths, or external inputs are used.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import pairwise

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
P = (1, 2)
Q = (1, 2, 2)
DEFECT = (2, 1)
Row = tuple[int, int, int, tuple[int, int] | None]


def require(ok: bool, label: str) -> None:
    """Fail a mathematical obligation also under optimized Python."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)


def v3(n: int) -> int:
    """Compute the finite valuation of a strictly positive integer."""
    if n <= 0:
        raise ValueError('valuation needs a positive integer')
    valuation = 0
    while n % 3 == 0:
        n //= 3
        valuation += 1
    return valuation


def inverse_row(u: int) -> Row | None:
    """Recover the only possible previous run with zero or one defect.

    Every divisibility test is exact. The parser keeps the actual source
    endpoint; it never normalizes, truncates, or caps its size.
    """
    if u <= 5 or u % 2 or u % 27 != 15:
        return None
    v = 5 * u - 48
    if v <= 0:
        return None
    h = v3(v)
    if h % 3 == 2:
        return None
    s = h // 3
    if s < 1:
        return None
    numerator = (v // 27**s) * 32**s + 48
    if numerator % 5:
        return None
    peak = numerator // 5
    z = v3(peak)
    if z % 2:
        r = (z - 1) // 2
        if r < 1:
            return None
        old = (peak // 9**r) * 8**r
        if old <= 5 or old % 2 or old % 27 != 15:
            return None
        return old, r, s, None
    j = z // 2
    after = (peak // 9**j) * 8**j
    numerator = 8 * after - 2
    if numerator <= 0 or numerator % 9:
        return None
    before = numerator // 9
    h = v3(before)
    if h % 2 == 0:
        return None
    i = (h - 1) // 2
    old = (before // 9**i) * 8**i
    if old <= 5 or old % 2 or old % 27 != 15:
        return None
    return old, i + j + 1, s, (i, j)


def run_word(r: int, s: int, defect: tuple[int, int] | None) -> tuple[int, ...]:
    """Expand a recovered row without omitting the transposed vertices."""
    if defect is None:
        return P * r + Q * s
    i, j = defect
    require(i >= 0 and j >= 0 and i + j + 1 == r, 'complete defect location')
    return P * i + DEFECT + P * j + Q * s


def forward(u: int, word: tuple[int, ...]) -> int:
    """Replay every original literal odd vertex with its exact valuation."""
    x = u - 5
    require(x > 0 and x % 2 == 1, 'positive ordinary source vertex')
    for exponent in word:
        numerator = 3 * x + 1
        divisor = 2**exponent
        require(numerator % divisor == 0, 'literal row division')
        x = numerator // divisor
        require(x > 0 and x % 2 == 1, 'exact positive odd row endpoint')
    return x + 5


def logs(q: int) -> tuple[F, F]:
    """Enclose log((q+1)/(q-1)) by a positive series and a tail bound."""
    lower = sum((F(2, (2 * j + 1) * q ** (2 * j + 1)) for j in range(120)), F(0))
    upper = lower + F(2 * q * q, 241 * q**241 * (q * q - 1))
    return lower, upper


def reduction_constants() -> None:
    """Certify every exposed numerical interface of the infinite reduction."""
    l2, u2 = logs(3)
    l3, u3 = logs(2)
    require(l2 > F(2, 3), 'elementary logarithm lower bound')
    require(32**19 < 27**20, 'backward growth exponent below twenty nineteenths')
    geometric = sum((F(20, 19) ** j for j in range(64)), F(0))
    require(geometric < 512, 'all sixty-four backward height factors')
    require(9**3 * 27**2 > 8**3 * 32**2, 'K less than six S')
    require(27**2 > 2**9, 'terminal logarithm lower bound')
    require(F(20, 9) < 4, 'minimum-to-valley upper constant')
    require(F(3, 2048) * 2**25 > 18435 + F(17, 3) * 25, 'infinite-tail base')
    require(F(3, 2048) > F(17, 2 * 2**25), 'infinite-tail derivative')
    p, q = 85137581, 53715833
    require(q * l3 - p * u2 > 0, 'first lower rational approximation')
    require(2**26 * (q * u3 - p * l2) < l2, 'first approximation error')
    constant = F(12293, 4)
    require(constant == 48 * 64 + F(5, 4), 'forcing bound covers every allowed run')
    require(constant * (3 * q + 1) < 2**39, 'first valley bound')
    require(
        F(3, 2048) * 32768 > 39,
        'period below thirty-two thousand seven hundred sixty-eight',
    )
    p, q = 50508, 31867
    require(q * l3 - p * u2 > 0, 'second lower rational approximation')
    error = q * u3 - p * l2
    require((l2 - 32768 * error) / q > F(1, 80000), 'complete small-period lower bound')
    require(constant * 80001 == F(983452293, 4), 'final valley forcing bound')
    require(constant * 80001 + 48 < 5 * 2**26, 'complete integer search interval')


def minimum_census() -> None:
    """Recompute the complete ordinary minimum floor used in the proof."""
    for start in range(3, 65536, 2):
        x, steps = start, 0
        while x >= start and steps < 100:
            z = 3 * x + 1
            x = z // (z & -z)
            steps += 1
        require(x < start, 'minimum census strict descent')


def valley_census() -> None:
    """Exhaust every possible minimum valley, allowing larger predecessors."""
    lower, upper = 65542, 2**26
    first = lower + (42 - lower) % 54
    starts = range(first, upper, 54)
    require(
        first == 65544 and first % 27 == 15 and first % 2 == 0,
        'correct first valley residue',
    )
    require(
        first - 54 < lower and starts[-1] + 54 >= upper,
        'both interval endpoints covered',
    )
    require(len(starts) == 1241543, 'complete valley domain size')
    counts = {'invalid': 0, 'below': 0, 'second_defect': 0}
    longest, largest, replayed = 0, 0, 0
    for start in starts:
        u, defects = start, 0
        for step in range(64):
            row = inverse_row(u)
            if row is None:
                counts['invalid'] += 1
                break
            old, r, s, defect = row
            require(
                forward(old, run_word(r, s, defect)) == u,
                'all accepted rows replay literally',
            )
            replayed += 1
            u = old
            defects += defect is not None
            longest = max(longest, step + 1)
            largest = max(largest, u)
            if defects > 1:
                counts['second_defect'] += 1
                break
            if u < start:
                counts['below'] += 1
                break
            require(u != start, 'no permitted closed source')
        else:
            require(False, 'inverse walk exhausted guard without resolution')
    require(sum(counts.values()) == len(starts), 'every starting valley resolved')
    require(
        counts == {'invalid': 1239493, 'below': 2020, 'second_defect': 30},
        'exact complete disposition',
    )
    require(replayed > 0 and longest == 3, 'nonvacuous inverse-row check')
    require(
        largest == 97482624 and largest > upper, 'larger original endpoints retained'
    )


def cylinder_start(word: tuple[int, ...]) -> int:
    """Construct an ordinary finite source with the preceding-valley residue."""
    n, total = 0, 0
    for exponent in word:
        n, total = 3 * n + 2**total, total + exponent
    modulus = 2 ** (total + 1)
    x = (2**total - n) * pow(3 ** len(word), -1, modulus) % modulus
    u = x + 5
    u += modulus * ((15 - u) * pow(modulus, -1, 27) % 27)
    if u <= 5:
        u += 27 * modulus
    require(u % 27 == 15 and u % 2 == 0, 'ordinary source cylinder and valley residue')
    return u


def coverage_controls() -> None:
    """Test both inverse branches and arbitrary finite-continuation construction."""
    for r in range(1, 7):
        for s in range(1, 7):
            for i in [None, *range(r)]:
                defect = None if i is None else (i, r - i - 1)
                word = run_word(r, s, defect)
                u = cylinder_start(word)
                end = forward(u, word)
                require(
                    inverse_row(end) == (u, r, s, defect),
                    'entire inverse-row parameter sample',
                )
    for length in (1, 2, 4, 8, 16, 64):
        rows = []
        for j in range(length):
            r, s = j % 3 + 1, (2 * j) % 4 + 1
            defect = (r // 2, r - r // 2 - 1) if j == length // 2 else None
            rows.append((r, s, defect))
        word = sum((run_word(*row) for row in rows), ())
        u = cylinder_start(word)
        original = u
        boundaries = [u]
        for row in rows:
            u = forward(u, run_word(*row))
            boundaries.append(u)
        for j in range(length - 1, -1, -1):
            r, s, defect = rows[j]
            require(
                inverse_row(u) == (boundaries[j], r, s, defect),
                'long ordinary continuation remains',
            )
            u = boundaries[j]
        require(u == original, 'all original open-path vertices recovered')
    for length in (4, 16, 64, 128):
        rows = [(1, 1, (0, 0) if j == length // 2 else None) for j in range(length)]
        word = sum((run_word(*row) for row in rows), ())
        u = cylinder_start(word)
        boundaries = [u]
        for row in rows:
            u = forward(u, run_word(*row))
            boundaries.append(u)
        require(min(boundaries) > 65542, 'high-minimum ordinary open-path control')
        require(
            all(a > b for a, b in pairwise(boundaries)),
            'backward valleys strictly increase',
        )
        for j in range(length - 1, -1, -1):
            r, s, defect = rows[j]
            require(
                inverse_row(u) == (boundaries[j], r, s, defect),
                'no fixed-depth rejection of open paths',
            )
            u = boundaries[j]
    for multiplier, sign, start, word in (
        (3, -1, 5, (1, 2)),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, 13, (1, 1, 5)),
        (5, 1, 17, (1, 3, 3)),
    ):
        x = start
        for exponent in word:
            numerator = multiplier * x + sign
            require(numerator % 2**exponent == 0, 'comparison row integral')
            x = numerator // 2**exponent
            require(x > 0 and x % 2 == 1, 'comparison row has exact valuation')
        require(x == start, 'comparison cycle preserved')


def main() -> int:
    """Run all declared obligations and propagate any failure."""
    evidence_parser(__doc__).parse_args()
    reduction_constants()
    minimum_census()
    coverage_controls()
    valley_census()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
