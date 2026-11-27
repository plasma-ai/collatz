"""Exact reset-cut, full-clock and height tests on ordinary and rational controls."""

from __future__ import annotations

from fractions import Fraction as F
from itertools import pairwise

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(condition: bool, name: str) -> None:
    """Record a check and stop immediately on failure."""
    if not CHECK.check(name, condition):
        raise RuntimeError(name)


def v2(x: F | int) -> int:
    """Return the exact rational two-adic valuation."""
    x = F(x)

    def val(n: int) -> int:
        """Return the valuation of a positive integer."""
        return (n & -n).bit_length() - 1

    return val(x.numerator) - val(x.denominator)


def cycle(word: list[int]) -> list[F]:
    """Reconstruct and check every state of a rational closed word."""
    c = 0
    a = 0
    for e in word:
        c = 3 * c + 2**a
        a += e
    d = 2**a - 3 ** len(word)
    require(d > 0, 'd > 0')
    x = F(c, d)
    states = []
    for e in word:
        states.append(x)
        require(v2(3 * x + 1) == e, 'v2(3 * x + 1) == e')
        x = (3 * x + 1) / 2**e
    require(x == states[0], 'x == states[0]')
    return states


def normalize(v: F, seam: F) -> tuple[int, F]:
    """Return the full clock and the representative in the chosen interval."""
    a = 0
    while v < seam:
        v *= 2
        a += 1
    while v >= 2 * seam:
        v /= 2
        a -= 1
    return (a, v)


def jumps(word: list[int], states: list[F]) -> list[tuple[F, int, int, F]]:
    """Extract every complete physical descent jump."""
    marks = [i for i, e in enumerate(word) if e > 1]
    out = []
    for j, i in enumerate(marks):
        following = marks[(j + 1) % len(marks)]
        s = (following - i) % len(word) or len(word)
        q = word[i] - 1
        v = 3 * (states[i] + 1) / 2
        landing = (v - 1) / 2**q
        t = (landing + 1) / 2**s
        require(v2(landing) == 0 and v2(t) == 0, 'v2(landing) == 0 and v2(t) == 0')
        require(
            3**s * t == 3 * (states[following] + 1) / 2,
            '3 ** s * t == 3 * (states[following] + 1) / 2',
        )
        out.append((v, q, s, t))
    return out


def good_cut(rows: list[tuple[F, int, int, F]]) -> tuple[F, F]:
    """Choose a rational cut outside the exact union of reset intervals."""
    maximum = max((v for v, q, s, t in rows))
    c = F(maximum.numerator // maximum.denominator + 1)
    arcs = []
    product = F(1)
    for v, q, _s, _t in rows:
        a, u = normalize(v, c)
        y = u + 2**a * (2**q - 1)
        require(u < y < 2 * u, 'u < y < 2 * u')
        product *= y / u
        if y < 2 * c:
            arcs.append((u, y))
        else:
            arcs.extend([(u, 2 * c), (c, y / 2)])
    require(product < 2, 'product < 2')
    arcs.sort()
    right = c
    gaps = []
    for left, end in arcs:
        if left > right:
            gaps.append((right, left))
        right = max(right, end)
    if right < 2 * c:
        gaps.append((right, 2 * c))
    require(gaps, 'gaps')
    left, right = max(gaps, key=lambda ab: ab[1] - ab[0])
    return ((left + right) / 2, product)


def check(word: list[int]) -> tuple[int, int, int, int, int, int, bool]:
    """Check the full cut operation and return its control table row."""
    states = cycle(word)
    if word == [2]:
        require(states == [F(1)], 'ordinary fixed cycle is exactly one')
    else:
        require(
            any(x.denominator > 1 for x in states), 'rational controls stay nonintegral'
        )
    require(min(states) >= 1, 'min(states) >= 1')
    rows = jumps(word, states)
    seam, product = good_cut(rows)
    require(
        product == F(2 ** sum(word), 3 ** len(word)),
        'product == F(2 ** sum(word), 3 ** len(word))',
    )
    clocks = [normalize(v, seam)[0] for v, q, s, t in rows]
    variation = 0
    for i, (v, q, s, _t) in enumerate(rows):
        a, u = normalize(v, seam)
        y = u + 2**a * (2**q - 1)
        require(seam <= y < 2 * seam, 'seam <= y < 2 * seam')
        if word == [2]:
            require(y.denominator == 1, 'ordinary reset is integral')
        exp = 0
        for _ in range(s):
            e = 1 if 3 * y < 4 * seam else 2
            y = 3 * y / 2**e
            exp += e
            require(seam <= y < 2 * seam, 'seam <= y < 2 * seam')
            if word == [2]:
                require(y.denominator == 1, 'ordinary homogeneous row is integral')
        anew, unew = normalize(rows[(i + 1) % len(rows)][0], seam)
        require(y == unew, 'y == unew')
        delta = anew - a
        require(q == exp - s + delta, 'q == exp - s + delta')
        D = exp - s
        require(
            2 ** (s + D - 1) < 3**s < 2 ** (s + D + 1),
            '2 ** (s + D - 1) < 3 ** s < 2 ** (s + D + 1)',
        )
        variation += abs(delta)
    m, X = (min(states), max(states))
    spread = max(clocks) - min(clocks)
    eligible = all((t >= 1 for v, q, s, t in rows))
    if eligible:
        require(
            4**5 * 2 ** (5 * spread) * (m + 1) ** 8 > 3**5 * (X + 1) ** 5,
            '3 ** 5 * (X + 1) ** 5 < 4 ** 5 * 2 ** (5 * spread) * (m + 1) ** 8',
        )
    print(
        'K, reset count, clock spread, total clock variation, min floor, max bits, t>=1',
        len(word),
        len(rows),
        spread,
        variation,
        m.numerator // m.denominator,
        (X.numerator // X.denominator).bit_length(),
        eligible,
    )
    return (
        len(word),
        len(rows),
        spread,
        variation,
        m.numerator // m.denominator,
        (X.numerator // X.denominator).bit_length(),
        eligible,
    )


def ordinary_paths() -> None:
    """Check the two unclosed descent jumps, retaining every integer row."""
    rows = [(F(15), 1, 3, F(1)), (F(27), 1, 1, F(7))]
    seam, _ = good_cut(rows)
    normalized = []
    for v, q, s, _ in rows:
        a, u = normalize(v, seam)
        y = u + 2**a * (2**q - 1)
        require(y.denominator == 1 and seam <= y < 2 * seam, 'ordinary integral reset')
        E = 0
        for _ in range(s):
            e = 1 if 3 * y < 4 * seam else 2
            y = 3 * y / 2**e
            E += e
            require(y.denominator == 1, 'ordinary integral homogeneous row')
        t = ((v - 1) / 2**q + 1) / 2**s
        anew, unew = normalize(3**s * t, seam)
        require(y == unew and q == E - s + anew - a, 'ordinary full clock equation')
        normalized.append((a, anew, q, s))
    require(seam == 43, 'exact ordinary path cut')
    require(normalized == [(2, 1, 1, 3), (1, 2, 1, 1)], 'ordinary path clocks')
    require(2 ** (1 + 3 - 1) < 3 ** (3 - 1), 'uncorrected W interval fails at q=1,s=3')
    path = [9, 7, 11, 17, 13, 5, 1]
    for x, y in pairwise(path):
        z = 3 * x + 1
        require(z // (z & -z) == y, 'complete ordinary alias path')
    require(normalize(F(18), seam)[1] == normalize(F(9), seam)[1], 'alias persists')
    print('ordinary path cut and clocks', seam, normalized)


def comparison_controls() -> None:
    """Retain the comparison cycles and the nested-return obstruction."""
    for multiplier, shift, start, expected in [
        (3, -1, 5, [5, 7]),
        (3, -1, 17, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, 13, [13, 33, 83]),
        (5, 1, 17, [17, 43, 27]),
    ]:
        x, states = (start, [])
        while not states or x != start:
            require(x not in states, 'comparison has no earlier repetition')
            states.append(x)
            y = multiplier * x + shift
            x = y // (y & -y)
        require(states == expected, 'comparison cycle retained')
    require((9 * 786403 + 5) // 4 == 1769408, 'first nested endpoint')
    require((9 * 786427 + 5) // 4 == 1769462, 'second nested endpoint')
    require(1769408 < 1769462 < 1769464 < 1769472, 'nested returns retained')


def main() -> int:
    """Run all cut and clock tests from their exact retained words."""
    evidence_parser(__doc__, quick=False).parse_args()
    fixed = check([2])
    require(fixed[:4] == (1, 1, 0, 0), 'ordinary fixed-cycle table')
    table = [
        (39, 16, (94, 55, 7, 14, 631, 17, True)),
        (83, 34, (200, 117, 15, 30, 1152, 25, True)),
        (188, 77, (453, 265, 32, 64, 720, 42, True)),
        (464, 190, (1118, 654, 79, 158, 723, 89, True)),
        (1016, 416, (2448, 1432, 173, 346, 731, 183, True)),
    ]
    for r, t, expected in table:
        require(
            check([1, 2] * r + [2] * t) == expected, 'full rational height-control row'
        )
    labels = {
        'P': [1, 2],
        'Q': [1, 1, 3],
        'd': [1, 2, 2],
        'R': [1, 3, 1],
        'V': [1, 3, 1, 1],
    }
    for word, expected in [
        ('PdPRVRPdVR', (29, 12, 0, 0, 196, 10, True)),
        ('PQVRPRVdPR', (29, 11, 1, 2, 193, 10, True)),
        ('RPRVdPQVRP', (29, 11, 1, 2, 194, 10, True)),
    ]:
        result = check([e for letter in word for e in labels[letter]])
        require(result == expected, 'full short-alphabet rational control row')
    ordinary_paths()
    comparison_controls()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
