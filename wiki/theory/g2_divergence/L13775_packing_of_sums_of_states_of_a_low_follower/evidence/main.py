#!/usr/bin/env python3
"""Exact finite checks for L13775, using the repository evidence harness.

From the repository root run
  .venv/bin/python -O wiki/theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/evidence/main.py
and append --quick for the smaller sample. Both modes reconstruct ordinary
integer followers, replay every prescribed digit, and enumerate unordered sums
with replacement. The full binary sample reaches d = 20 and L = 404, the
quick sample d = 8 and L = 176. Both modes check the first growing lift
of each four-digit binary word, the two specified ties at 57, the orbit of
8, a two-step block example, and the other six alphabet widths. The full
run takes under a minute. The general bounds on loss and on families of
pairwise comparisons are proved on the proof page.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import comb

from tools import Checker, evidence_parser

INDEX_CHOICES = {2: 6, 3: 10, 4: 12, 5: 14, 8: 18, 9: 19}


def orbit(start: int, length: int) -> list[int]:
    """Iterate f directly, including the state after the final digit."""
    states = [start]
    for _ in range(length):
        value = states[-1]
        states.append(value + value // 8)
    return states


def follower(word: list[int], minimum: int) -> list[int]:
    """Solve the final block congruence and check the actual orbit digit by digit."""
    deposit, modulus = 0, 1
    for digit in word:
        deposit = 9 * deposit + modulus * digit
        modulus *= 8
    residue = deposit * pow(9, -len(word), modulus) % modulus
    start = minimum + (residue - minimum) % modulus
    states = orbit(start, len(word))
    if start < minimum or [value % 8 for value in states[:-1]] != word:
        raise ValueError(f'failed to realize the prescribed word at {start}')
    return states


def sum_counts(states: list[int], mass: int) -> Counter[int]:
    """Count every index multiset once and check the count before testing its fibers."""
    counts = Counter(map(sum, combinations_with_replacement(states, mass)))
    expected = comb(len(states) + mass - 1, mass)
    if counts.total() != expected:
        raise ValueError(f'mass {mass}: enumerated {counts.total()} of {expected} rows')
    return counts


def check_constants() -> bool:
    """Locate each largest-index bound between consecutive rational powers."""
    ratio = Fraction(9, 8)
    return ratio**6 > 2 and ratio**38 > 81 and all(
        ratio ** (count - 1) <= mass < ratio**count
        for mass, count in INDEX_CHOICES.items()
    )


def check_binary(quick: bool) -> tuple[bool, str]:
    """On two words per length check every mass from one through nine."""
    dimensions = (2, 4, 8) if quick else (2, 4, 8, 12, 16, 20)
    peaks = {8: 0, 9: 0}
    for d in dimensions:
        length = 19 * d + 24
        words = (
            [i % 2 for i in range(length)],
            [i.bit_count() % 2 for i in range(length)],
        )
        for word in words:
            states = follower(word, 2)[: d + 1]
            for mass in range(1, 10):
                peak = max(sum_counts(states, mass).values())
                limit = {8: 18, 9: 342}.get(mass, 1)
                if peak > limit:
                    return False, f'M_0={states[0]}, d={d}, K={mass}, multiplicity={peak}'
                if mass in peaks:
                    peaks[mass] = max(peaks[mass], peak)
    print(
        f'    {2 * len(dimensions)} binary followers, through d={dimensions[-1]}, '
        f'L={19 * dimensions[-1] + 24}, largest multiplicities at 8 and 9: '
        f'{peaks[8]}, {peaks[9]}'
    )
    return True, ''


def check_blocks(quick: bool) -> tuple[bool, str]:
    """Use blocks (u,1) with deposits 8+9u at the mass limit 63."""
    d = 2 if quick else 3
    length = 19 * d + 24
    letters = [i.bit_count() % 2 for i in range(length)]
    digits = [digit for letter in letters for digit in (letter, 1)]
    boundaries = follower(digits, 2)[::2]
    deposits = [
        81 * x - 64 * y for x, y in zip(boundaries[:-1], boundaries[1:], strict=True)
    ]
    if deposits != [8 + 9 * letter for letter in letters] or set(deposits) != {8, 17}:
        return False, 'the actual two-step deposits differ from 8+9u'
    counts = sum_counts(boundaries[: d + 1], 63)
    return len(counts) == comb(d + 63, 63), f'd={d}, {len(counts)} distinct sums'


def check_other_widths(quick: bool) -> tuple[bool, str]:
    """Test the three multiplicity ranges at each width and on the orbit of 8."""
    d = 4 if quick else 8
    for width in range(2, 8):
        threshold = 7 // width + 1
        word = [i % (width + 1) for i in range(19 * d + 24)]
        states = follower(word, width + 1)[: d + 1]
        bounds = [1] * (threshold - 1)
        choices = INDEX_CHOICES[threshold]
        bounds.extend([choices, choices * INDEX_CHOICES[threshold + 1]])
        for mass, bound in enumerate(bounds, start=1):
            peak = max(sum_counts(states, mass).values())
            if peak > bound:
                return False, f'R={width}, K={mass}, multiplicity={peak}, bound={bound}'
    # A growing orbit with all digits allowed needs only the d transitions.
    states = orbit(8, 20 if quick else 64)
    for mass, bound in ((1, 1), (2, 6), (3, 60)):
        peak = max(sum_counts(states, mass).values())
        if peak > bound:
            return False, f'orbit of 8, K={mass}, multiplicity={peak}, bound={bound}'
    return True, ''


def check_short_ties() -> tuple[bool, str]:
    """Check both primitive equalities and their first unequal shifts at 57."""
    states = orbit(57, 4)
    digits = [value % 8 for value in states]
    if states != [57, 64, 72, 81, 91] or digits != [1, 0, 0, 1, 3]:
        return False, f'unexpected orbit {states}'
    examples = (
        ([0] * 3 + [3] * 5, [2] * 8),
        ([0] * 6 + [2] + [3] * 2, [1] * 9),
    )
    for left, right in examples:
        lhs, rhs = ([states[j] for j in row] for row in (left, right))
        if (sum(lhs), sum(rhs)) != (576, 576):
            return False, f'mass {len(left)}: unequal starting sums'
        if (sum(x % 8 for x in lhs), sum(x % 8 for x in rhs)) != (8, 0):
            return False, f'mass {len(left)}: wrong digit totals'
        if tuple(sum(states[j + 1] for j in row) for row in (left, right)) != (647, 648):
            return False, f'mass {len(left)}: wrong split'
        for mass in range(1, len(left)):
            lhs_sums = set(map(sum, combinations(lhs, mass)))
            if any(sum(parts) in lhs_sums for parts in combinations(rhs, mass)):
                return False, f'mass {len(left)}: proper subidentity at mass {mass}'
    return True, ''


def check_four_digits() -> tuple[bool, str]:
    """Check all tied pairs on the first growing lift of each four-digit binary word."""
    followers = low_ties = splits = 0
    words: set[tuple[int, ...]] = set()
    for start in range(2, 8**4 + 2):
        states = orbit(start, 4)
        digits = [value % 8 for value in states[:4]]
        if max(digits) > 1:
            continue
        followers += 1
        words.add(tuple(digits))
        for mass in range(1, 9):
            fibers: dict[int, list[tuple[int, int]]] = {}
            for row in combinations_with_replacement(range(4), mass):
                total = sum(states[j] for j in row)
                shifted = sum(states[j + 1] for j in row)
                digit_sum = sum(digits[j] for j in row)
                fibers.setdefault(total, []).append((shifted, digit_sum))
            if sum(map(len, fibers.values())) != comb(mass + 3, mass):
                return False, f'M_0={start}, K={mass}: incomplete multiset count'
            for members in fibers.values():
                for (x, u), (y, v) in combinations(members, 2):
                    if mass < 8:
                        low_ties += 1
                        if x != y:
                            return False, f'M_0={start}, K={mass}: a tie splits'
                    elif x != y:
                        splits += 1
                        if {u, v} != {0, 8} or 8 * (x - y) != v - u:
                            return False, f'M_0={start}: split with digit totals {u}, {v}'
    print(
        f'    {followers} four-digit followers, {low_ties} ties below mass 8, '
        f'{splits} splits at 8'
    )
    observed = (len(words), followers, low_ties, splits)
    return observed == (16, 16, 35, 3), f'four-digit counts {observed}'


def check_octal_control() -> tuple[bool, str]:
    """Require both failures of binary packing when all eight digits are allowed."""
    states = orbit(8, 9)
    if [value % 8 for value in states[:8]] != list(range(8)):
        return False, f'unexpected digits from 8 in {states}'
    counts = sum_counts(states[:5], 8)
    if counts[80] != 33:
        return False, f'80 has {counts[80]} representations at d=4'
    pairs = sum_counts(states[:5], 2)
    if states[0] + states[3] != 19 or states[1] + states[2] != 19 or pairs[19] != 2:
        return False, 'the two representations 8+11 and 9+10 were not recovered'
    # At width seven a first split can have digit totals 6 and 14.
    if states[6] + states[8] != 2 * states[7] or states[7] + states[9] == 2 * states[8]:
        return False, '14+16 and 15+15 did not tie and then split'
    if ((states[6] % 8) + (states[8] % 8), 2 * (states[7] % 8)) != (6, 14):
        return False, 'wrong digit totals in the width-seven split'
    return True, ''


def main(argv: list[str] | None = None) -> int:
    """Run the selected sample and return the shared harness verdict."""
    parser = evidence_parser('Check packing and first carries for L13775.')
    args = parser.parse_args(argv)
    check = Checker()
    print(f'L13775 [{"quick" if args.quick else "full"}], exact integers and fractions')
    check.check('Powers of 9/8 at the stated bounds', check_constants())
    check.check(
        'Binary followers, every multiset at masses 1 through 9', *check_binary(args.quick)
    )
    check.check(
        'Two-step blocks, all 63-sums at the packing limit', *check_blocks(args.quick)
    )
    check.check(
        'Alphabet widths 2 through 7 at their own thresholds',
        *check_other_widths(args.quick),
    )
    check.check(
        'Every four-digit binary word, persistence below 8 and opposed digits at a split',
        *check_four_digits(),
    )
    check.check(
        'Both primitive ties at 57 give 576 and split to 647 and 648', *check_short_ties()
    )
    check.check(
        'Orbit of 8: 33 representations of 80 and 8+11 = 9+10', *check_octal_control()
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
