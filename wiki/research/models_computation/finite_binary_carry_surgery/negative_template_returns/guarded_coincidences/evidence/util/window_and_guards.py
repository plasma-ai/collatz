"""Exact checks for the finite-window threshold and the nonhomogeneous guard."""

from __future__ import annotations

from fractions import Fraction as F

from .audit import cycle, word
from .common import require


def predicate(xs: list[int], q: int, k: int) -> tuple[bool, list[int]]:
    """Test the all-phase residue-size predicate at one exact precision."""
    mod = 2**k
    rr = [x * pow(q, -1, mod) % mod for x in xs]
    return (all((F(x, q) >= r for x, r in zip(xs, rr))), rr)


def run(inp: dict[str, object]) -> dict[str, object]:
    """Check residue guards, the threshold controls and the literal mean prefix."""
    witness = cycle(59, 361)
    require(word(witness) == '1101010101', "word(witness) == '1101010101'")
    require(max(witness) == 886, 'max(witness) == 886')
    require(
        F(361, 59) < 683 and F(886, 59) < F(986, 13),
        'F(361, 59) < 683 and F(886, 59) < F(986, 13)',
    )
    high = cycle(355, 30449)
    lowpass, _rs = predicate(high, 355, 6)
    require(
        lowpass and any(x % 355 for x in high),
        'lowpass and any((x % 355 for x in high))',
    )
    fixed = []
    for row in inp['certified']:
        q = row['q']
        xs = cycle(q, row['min'])
        k = 1
        while 2 ** (k - 1) <= F(max(xs), q):
            k += 1
        passes, _ = predicate(xs, q, k)
        require(not passes, 'not passes')
        fixed.append({'q': q, 'min': min(xs), 'max': max(xs), 'k': k, 'passes': passes})
    for q in [1, 5, 7, 55]:
        xs = [q, 2 * q]
        for k in [1, 2, 3, 10]:
            require(predicate(xs, q, k)[0], 'predicate(xs, q, k)[0]')
    source = 4079
    negative = -17
    mean = F(source + negative, 2)
    path = [int(mean)]
    for _ in range(11):
        require(
            source % 2 == negative % 2 == mean % 2,
            'source % 2 == negative % 2 == mean % 2',
        )
        bit = source % 2
        source = (3 * source + 1) // 2 if bit else source // 2
        negative = (3 * negative + 1) // 2 if bit else negative // 2
        mean = (3 * mean + 1) / 2 if bit else mean / 2
        require(
            mean.denominator == 1 and mean == F(source + negative, 2),
            'mean.denominator == 1 and mean == F(source + negative, 2)',
        )
        require(0 < mean < source, '0 < mean < source')
        path.append(int(mean))
    require(
        negative == -17 and source == 4357 and (mean == 2170),
        'negative == -17 and source == 4357 and (mean == 2170)',
    )
    require(
        path[0] == 2031 and path[-1] - path[0] == 139,
        'path[0] == 2031 and path[-1] - path[0] == 139',
    )
    result = {
        'unit_guard': {
            'q': 59,
            'source': witness,
            'word': word(witness),
            'normalized_start': str(F(361, 59)),
            'normalized_max': str(F(886, 59)),
        },
        'proper_window': {
            'q': 355,
            'k': 6,
            'min': 30449,
            'max': max(high),
            'passes': lowpass,
        },
        'high_precision': fixed,
        'literal_prefix': path,
    }
    return result
