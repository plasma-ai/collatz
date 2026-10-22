"""Exact controls for order separation, minimum pinning and parity decoding.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/evidence/main.py

All parity words through length 10; positive minimum-rotated words through
length 12; first coefficient crossings from starts 2..128; three retained
(65,41) survivors and repetitions 1,2,4,88,90; a retained one-period floor
counterexample, a paradoxical segment and ten literal affine cycles.
Three growing segments with fixed endpoint arithmetic signatures, and
two noninvariant point sets on opposite sides of the pair-energy identity.
Arithmetic is integer or Fraction. Dependencies: standard library and
repository tools. Default and --quick have identical coverage. Runtime:
under one minute. These checks prove no unbounded stopping-time or cycle
exclusion assertion. No external code or cached success is consumed.
"""

from __future__ import annotations

import json
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path

from util.supplier_checks import supplier_checks

from tools import Checker, evidence_parser


def bits(text: str) -> tuple[int, ...]:
    """Read a literal binary fixture in chronological order."""
    return tuple(map(int, text))


def carry(word: tuple[int, ...]) -> int:
    """Evaluate the defining sum directly, from its last one backwards."""
    total, later_power = 0, 1
    for i in range(len(word) - 1, -1, -1):
        if word[i]:
            total += 2**i * later_power
            later_power *= 3
    return total


def rotations(word: tuple[int, ...]) -> list[int]:
    """Evaluate every rotation from its defining carry sum."""
    return [carry(word[i:] + word[:i]) for i in range(len(word))]


def core6(value: int) -> int:
    """Remove every factor of two and three, retaining zero as zero."""
    value = abs(value)
    for prime in (2, 3):
        while value and value % prime == 0:
            value //= prime
    return value


def least_pair(values: list[int]) -> tuple[int, int, int] | None:
    """Return the smallest nonzero pair core and its zero-based indices."""
    pairs = [(core6(a - b), i, j) for i, a in enumerate(values)
             for j, b in enumerate(values[:i]) if a != b]
    return min(pairs) if pairs else None


def literal(start: int, length: int, offset: int = 1) -> tuple[list[int], tuple[int, ...]]:
    """Run the integer affine map with its actual parity at every step."""
    values, word = [start], []
    for _ in range(length):
        n = values[-1]
        bit = n % 2
        word.append(bit)
        values.append((3 * n + offset) // 2 if bit else n // 2)
    return values, tuple(word)


def address(word: tuple[int, ...]) -> int:
    """Compute the least parity residue by one modular inverse."""
    modulus = 2**len(word)
    return (-carry(word) * pow(3**sum(word), -1, modulus)) % modulus


def periodic_prefix(word: tuple[int, ...], length: int) -> tuple[int, ...]:
    """Take the specified prefix of the infinitely repeated word."""
    return (word * ((length + len(word) - 1) // len(word)))[:length]


@cache
def pin(length: int, weight: int) -> int:
    """Exact floor of 1/(2^(A/K)-3), for a positive conductor."""
    if weight < 1 or 2**length <= 3**weight:
        raise ValueError('The product pin requires a positive conductor and weight')

    def inside(n: int) -> bool:
        return 2**length * n**weight <= (3 * n + 1)**weight

    low, high = 0, 1
    while inside(high):
        high *= 2
    while high - low > 1:
        middle = (low + high) // 2
        if inside(middle):
            low = middle
        else:
            high = middle
    return low


def mismatch_check(word: tuple[int, ...], n: int, bound: int) -> bool:
    """Check the claimed return-defect bound and exact disagreement index."""
    length, weight = len(word), sum(word)
    values, observed = literal(n, length)
    if observed != word or not 1 <= n <= bound:
        return False
    q = values[-1] - n
    extra = (weight - 1).bit_length()
    extended = periodic_prefix(word, length + extra)
    _, observed_extended = literal(n, len(extended))
    if 3 * abs(q) >= weight:
        return False
    if q == 0:
        return observed_extended == extended
    valuation = (abs(q) & -abs(q)).bit_length() - 1
    first = length + valuation
    disagreements = [i for i, pair in enumerate(zip(observed_extended, extended, strict=True))
                     if pair[0] != pair[1]]
    return bool(disagreements) and disagreements[0] == first < len(extended)


def finite_checks(checks: Checker) -> None:
    """Check the complete finite convention domains stated in the module."""
    addresses = True
    for length in range(1, 11):
        for word in product((0, 1), repeat=length):
            residue = address(word)
            for lift in (0, 1, 2):
                _, observed = literal(residue + lift * 2**length, length)
                addresses &= observed == word
    checks.check('all parity cylinders through length 10, with three integer lifts', addresses)

    decoder = products = candidates = congruences = True
    closed_seen = empty_pin_seen = nonclosed_seen = False
    for length in range(2, 13):
        for word in product((0, 1), repeat=length):
            weight = sum(word)
            delta = 2**length - 3**weight
            if weight == 0 or delta <= 0:
                continue
            carries = rotations(word)
            if carries[0] != min(carries):
                continue
            s = carries[0]
            bound = pin(length, weight)
            total_length = length + (weight - 1).bit_length()
            residue = address(periodic_prefix(word, total_length))
            closed = s % delta == 0
            decoder &= (residue <= bound) == closed
            decoder &= not closed or residue == s // delta
            products &= 2**length * s**weight <= (3 * s + delta)**weight
            products &= 3 * max(s, delta * bound) < weight * 2**length
            closed_seen |= closed
            nonclosed_seen |= not closed
            empty_pin_seen |= bound == 0
            for prefix_length in range(1, total_length + 1):
                r = address(periodic_prefix(word, prefix_length))
                congruences &= (delta * r - s) % 2**prefix_length == 0
            for n in range(max(1, address(word)), bound + 1, 2**length):
                candidates &= mismatch_check(word, n, bound)
    checks.check('positive minimum decoder through length 12, with closing and empty cases',
                 decoder and closed_seen and empty_pin_seen and nonclosed_seen)
    checks.check('minimum product, strict numerator bound and every prefix congruence',
                 products and congruences)
    checks.check('return-defect assertion for every small in-pin parity candidate', candidates)

    crossing = True
    for start in range(2, 129):
        value, word, weight = start, [], 0
        for length in range(1, 1025):
            bit = value % 2
            word.append(bit)
            weight += bit
            value = (3 * value + 1) // 2 if bit else value // 2
            if 3**weight < 2**length:
                break
        else:
            raise RuntimeError('Finite first-crossing diagnostic exceeded its declared cap')
        w = tuple(word)
        s, delta = carry(w), 2**length - 3**weight
        crossing &= s == min(rotations(w)) and address(w) <= start
        crossing &= (value - start) * 2**length == s - delta * start
        crossing &= (value < start) == (Fraction(s, delta) < start)
    checks.check('first-crossing fixed-point reduction on starts 2..128', crossing)


def survivor_checks(checks: Checker, fixtures: list[dict]) -> None:
    """Reconstruct the three retained survivors and their named repetitions."""
    for number, fixture in enumerate(fixtures, 1):
        word = bits(fixture['word'])
        length, weight = len(word), sum(word)
        delta = 2**length - 3**weight
        carries = rotations(word)
        pair = least_pair(carries)
        bound = pin(length, weight)
        cofactor = delta // gcd(carries[0], delta)
        exact = (length, weight, delta) == (fixture['A'], fixture['K'], fixture['delta'])
        exact &= carries[0] == min(carries) == fixture['minimum_numerator']
        exact &= len(set(carries)) == length and pair is not None
        exact &= pair == (fixture['least_core'], *fixture['least_pair'])
        exact &= pair is not None and pair[0] > delta
        exact &= cofactor == fixture['cofactor'] > 1
        exact &= carries[0] // delta == fixture['minimum_floor']
        exact &= bound == fixture['M'] and carries[0] < delta * bound
        exact &= address(word) == fixture['residue'] > bound
        exact &= 7 * weight > 4 * length and 3**weight < 2**length
        checks.check(f'exact minimum, all pairs, nonclosure and pin for survivor {number}', exact)

        repeats = True
        for repeat in (1, 2, 4, 88, 90):
            repeated = word * repeat
            new_delta = 2**(length * repeat) - 3**(weight * repeat)
            phi, remainder = divmod(new_delta, delta)
            observed = [carry((word[i:] + word[:i]) * repeat) for i in range(length)]
            repeats &= remainder == 0 and gcd(phi, 6) == 1
            repeats &= observed == [phi * s for s in carries]
            observed_pair = least_pair(observed)
            repeats &= observed_pair == (phi * fixture['least_core'], *fixture['least_pair'])
            repeats &= gcd(observed[0], new_delta) * cofactor == new_delta
            repeats &= carry(repeated) == phi * carries[0]
            repeats &= 2**(length * repeat) * bound**(weight * repeat) <= (
                3 * bound + 1)**(weight * repeat)
            repeats &= 2**(length * repeat) * (bound + 1)**(weight * repeat) > (
                3 * bound + 4)**(weight * repeat)
            if repeat >= 88:
                repeats &= new_delta >= 2**(length * repeat - 1)
        checks.check(f'literal repetitions and deep-strip boundaries for survivor {number}', repeats)
    checks.check('uniform Bernoulli threshold for the retained ray',
                 88 * (2**65 - 3**41) >= 2**65)


def other_controls(checks: Checker, fixtures: dict) -> None:
    """Check the shortcut counterexamples and literal signed affine cycles."""
    fixture = fixtures['one_period_floor']
    word = bits(fixture['word'])
    length, weight = len(word), sum(word)
    delta, s = 2**length - 3**weight, carry(word)
    values, observed = literal(fixture['residue'], length)
    pair = least_pair(rotations(word))
    checks.check('one-period floor shortcut fails at the retained real minimum',
                 (length, weight, delta, s) == (fixture['A'], fixture['K'],
                                                fixture['delta'], fixture['minimum_numerator'])
                 and s == min(rotations(word)) and s // delta == fixture['minimum_floor']
                 and address(word) == fixture['residue'] <= pin(length, weight) == fixture['M']
                 and observed == word and values[-1] == fixture['endpoint']
                 and s % delta != 0
                 and pair == (fixture['least_core'], *fixture['least_pair'])
                 and fixture['least_core'] < delta)
    checks.check('nonzero return defect is rejected at its exact bit',
                 values[-1] - values[0] == -1
                 and address(periodic_prefix(word, length + 1)) == 47 + 2**54
                 and mismatch_check(word, 47, fixture['M']))

    fixture = fixtures['paradoxical_segment']
    word = bits(fixture['word'])
    values, observed = literal(fixture['start'], len(word))
    first = next(i for i in range(1, len(word) + 1) if 3**sum(word[:i]) < 2**i)
    checks.check('arbitrary coefficient crossing does not replace the first crossing',
                 observed == word and values == fixture['values']
                 and first == fixture['first_coefficient_crossing']
                 and values[first] < values[0] < values[-1]
                 and 3**sum(word) < 2**len(word))

    for fixture in fixtures['affine_controls']:
        word = bits(fixture['word'])
        offset, start = fixture['offset'], fixture['start']
        values, observed = literal(start, len(word), offset)
        delta = 2**len(word) - 3**sum(word)
        carries = rotations(word)
        pair = least_pair(values[:-1])
        least = pair[0] if pair is not None else None
        valid = observed == word and values[-1] == start
        valid &= len(set(values[:-1])) == len(word)
        valid &= offset * carry(word) == delta * start
        valid &= least == fixture['least_core_values']
        valid &= all(offset * s == delta * value
                     for s, value in zip(carries, values[:-1], strict=True))
        core_pair = least_pair(carries)
        if offset == 1:
            valid &= core_pair is None or core_pair[0] >= abs(delta)
            valid &= abs(delta) // gcd(carries[0], abs(delta)) == 1
            if start < 0:
                valid &= min(map(abs, values)) == abs(start)
        else:
            valid &= min(values) == start and gcd(start, offset) == 1
            valid &= delta // gcd(carries[0], delta) == offset
            valid &= core_pair is not None and core_pair[0] < delta
            if start in (187, 347, 3811, 7055):
                valid &= start > offset**2
        checks.check(f'literal sign and affine control at offset {offset}, start {start}', valid)


def main() -> int:
    """Execute every required check and return a nonzero code on failure."""
    evidence_parser(__doc__).parse_args()
    fixtures = json.loads((Path(__file__).parent / 'assets' / 'witnesses.json').read_text())
    checks = Checker()
    finite_checks(checks)
    survivor_checks(checks, fixtures['survivors'])
    other_controls(checks, fixtures)
    supplier_checks(checks, fixtures)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
