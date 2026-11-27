"""Check the global pair-capacity obstruction and its infinite-tail constants.

From the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1139_global_pair_capacity_obstruction/evidence/main.py
Default and --quick both check all smooth moduli through 2**32, with
every positive smooth weight below the respective height, the exact
tail constants, two cell bounds, and eight literal affine controls.
Integer and Fraction arithmetic only; normally below two seconds and
well below 2 GiB. Python and tools are the only dependencies. No output
files are written. The canonical word asset is resolved relative to this
script. The proof supplies the infinite tail and general cell bounds.

This does not check the imported P/U-absence argument or prove L526.
"""

from __future__ import annotations

import json
from bisect import bisect_left
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
ASSET = (
    Path(__file__).resolve().parents[2]
    / 'L1057_uniform_weighted_pair_certificate/evidence/assets/word.json'
)
SWAPS = ((155, 147), (149, 145), (185, 135), (154, 183), (184, 173))


def require(ok: bool, label: str) -> None:
    """Keep every required obligation active under optimized Python."""
    if not CHECKER.check(label, bool(ok)):
        raise ArithmeticError(label)


def rotated_sums(word: list[int]) -> tuple[int, list[int]]:
    """Reconstruct every numerator from its defining rotated sum."""
    k = len(word)
    conductor = 2 ** sum(word) - 3**k
    threes = [3**j for j in range(k)]
    numerators = []
    for i in range(k):
        numerator, two = 0, 1
        for j in range(k):
            numerator += threes[k - 1 - j] * two
            two *= 2 ** word[(i + j) % k]
        numerators.append(numerator)
    return conductor, numerators


def smooth(limit: int) -> list[int]:
    """Enumerate exactly the positive 2,3-smooth integers at most limit."""
    result = []
    power_two = 1
    while power_two <= limit:
        value = power_two
        while value <= limit:
            result.append(value)
            value *= 3
        power_two *= 2
    return sorted(result)


def core(value: int, prime: int = 3) -> int:
    """Remove all factors 2 and prime from the absolute value."""
    value = abs(value)
    if not value:
        return 0
    for p in (2, prime):
        while value % p == 0:
            value //= p
    return value


def integral_orbit(seed: int, multiplier: int, offset: int) -> list[int]:
    """Recover one of the specified small integer control cycles."""
    states: list[int] = []
    value = seed
    for _ in range(100):
        if value in states:
            require(value == seed, 'control closes at its seed')
            return states
        states.append(value)
        value = multiplier * value + offset
        require(value != 0, 'nonzero control image')
        exponent = 0
        while value % 2 == 0:
            value //= 2
            exponent += 1
        require(exponent > 0, 'positive odd-branch valuation')
    raise ArithmeticError('control did not close within its declared limit')


def finite_capacity(conductor: int, numerators: list[int]) -> None:
    """Count labelled unordered pairs, retaining duplicate point values."""
    maximum = 2**32
    weights = smooth(maximum * conductor // min(numerators))
    best = Fraction(0)
    best_row = (0, 0, 0)
    scales = 0
    for modulus in smooth(maximum):
        cap = modulus * conductor
        if cap <= 2 * min(numerators):
            continue
        weighted = []
        for numerator in numerators:
            for weight in weights:
                if weight * numerator >= cap:
                    break
                weighted.append(weight * numerator)
        weighted.sort()
        pairs = 0
        for i, value in enumerate(weighted):
            end = bisect_left(weighted, cap - value, i)
            pairs += end - i
        require(2 * pairs < modulus, f'finite capacity at modulus {modulus}')
        ratio = Fraction(2 * pairs, modulus)
        if ratio > best:
            best = ratio
            best_row = modulus, len(weighted), pairs
        scales += 1
    require(scales == 288, 'all nonempty finite smooth scales')
    require(best == Fraction(19541, 49152), 'exact maximal finite count ratio')
    require(best_row == (1179648, 777, 234492), 'finite maximizer')
    print('288 nonempty smooth scales: maximum 2N/M = 19541/49152.')


def controls() -> None:
    """Check the actual control itineraries and positive weighted quartets."""
    patterns = ((1, 1, 1, 1), (1, 2, 3, 4), (2, 3, 6, 9), (3, 4, 8, 27))
    specifications = (
        (1, 3, 1),
        (-1, 3, 1),
        (-5, 3, 1),
        (-17, 3, 1),
        (5, 3, -1),
        (17, 3, -1),
        (13, 5, 1),
        (17, 5, 1),
    )
    count = 0
    for seed, multiplier, offset in specifications:
        states = integral_orbit(seed, multiplier, offset)
        for indices in combinations_with_replacement(range(len(states)), 4):
            for weights in patterns:
                value = sum(weights[j] * states[indices[j]] for j in range(4))
                require(
                    value == 0 or core(value, multiplier) >= 1,
                    'integer affine control norm',
                )
                count += 1
    require(count == 1848, 'all declared control quartets')
    print('Eight literal affine controls: 1848 weighted quartets accepted.')


def main() -> int:
    """Reconstruct the fixture and execute every finite proof obligation."""
    evidence_parser(__doc__).parse_args()
    word = json.loads(ASSET.read_text())
    require(
        isinstance(word, list)
        and len(word) == 306
        and all(type(e) is int and e >= 1 for e in word),
        'canonical valuation-word domain',
    )
    for i, j in SWAPS:
        word[i], word[j] = word[j], word[i]
    conductor, numerators = rotated_sums(word)
    k, a = len(word), sum(word)
    require((a, k, sum(e > 1 for e in word)) == (485, 306, 110), 'fixture totals')
    require(gcd(a, k) == 1, 'primitivity from coprime totals')
    require(
        conductor > 0 and all(gcd(n, 6) == 1 for n in [conductor, *numerators]),
        'positive conductor and unit numerators',
    )
    require(
        all(
            2 ** word[i] * numerators[(i + 1) % k] == 3 * numerators[i] + conductor
            for i in range(k)
        ),
        'direct rotated sums satisfy the literal recurrence',
    )
    require(min(numerators) > 2048 * conductor, 'strict lower bound for the tail')
    precision = 2**80
    reciprocal_upper = Fraction(
        sum(conductor * precision // n for n in numerators) + k, precision
    )
    pair_upper = Fraction(
        sum(
            conductor * precision // (numerators[i] + numerators[j])
            for i, j in combinations_with_replacement(range(k), 2)
        )
        + k * (k + 1) // 2,
        precision,
    )
    require(pair_upper < Fraction(28, 1000), 'certified reciprocal pair enclosure')
    require(2 * (k + 1) * conductor < 3**k, 'unweighted cell barrier')
    require(
        Fraction(6279, 10000)
        < Fraction(2 * (k + 1) * conductor, 3**k)
        < Fraction(6280, 10000),
        'exact unweighted cell interval',
    )
    require(reciprocal_upper < 4 * Fraction(conductor, 3**k), 'reciprocal bound on Z')
    quartet = sum(numerators[i] for i in (151, 159, 169, 170))
    require(
        Fraction(262698, 100000000)
        < Fraction(core(quartet), conductor)
        < Fraction(262699, 100000000),
        'positive quartet certificate survives the capacity failure',
    )
    finite_capacity(conductor, numerators)
    tail_base = 102 * 25**2
    require(tail_base * (tail_base + 1) < 2**32, 'all-modulus tail base')
    require(26**4 < 2 * 25**4, 'all-modulus tail ratio')
    require(3**2 > 2**3, 'smooth-weight lattice triangle')
    near_a, near_k = 301994, 190537
    near_d = 2**near_a - 3**near_k
    near_bound = Fraction((1764 * near_k + 75) * near_d, 25 * 3**near_k)
    require(
        near_d > 0 and Fraction(86, 100) < near_bound < Fraction(87, 100),
        'exact near-critical weighted cell',
    )
    require(
        Fraction(5, 7) ** 2 > Fraction(1, 2) and Fraction(7, 12) ** 2 > Fraction(1, 3),
        'elementary square-root bounds',
    )
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
