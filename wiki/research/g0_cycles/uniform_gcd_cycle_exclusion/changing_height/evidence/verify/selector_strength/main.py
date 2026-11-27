"""Exact controls for the focused changing-height selector assessment.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/verify/selector_strength/main.py

Checks nine specified integer cycles, every rotation and repetition through
six of every word of length one through five over {1,2,3}, and the complete
35-word half-target cell for the integral-sum counterfeit. Arithmetic is exact.
All inputs are below; no files, network, or prior output are read. Runtime is
normally a few seconds, with small memory use. These checks do not classify
all cycles or settle either open implication in the accompanying assessment.
"""

from __future__ import annotations

from collections.abc import Iterator
from fractions import Fraction
from itertools import combinations, product
from math import gcd

from tools import Checker, evidence_parser


def numerator(word: tuple[int, ...], multiplier: int = 3) -> int:
    """Compose a positive-forcing affine word's numerator exactly."""
    value = 0
    prefix = 0
    for exponent in word:
        value = multiplier * value + 2**prefix
        prefix += exponent
    return value


def rotate(word: tuple[int, ...], cut: int) -> tuple[int, ...]:
    """Move the selected cyclic phase to the first position."""
    return word[cut:] + word[:cut]


def primitive_length(word: tuple[int, ...]) -> int:
    """Find the least exact word period by its divisors."""
    for length in range(1, len(word) + 1):
        if len(word) % length == 0:
            if word == word[:length] * (len(word) // length):
                return length
    raise ValueError('No period found')


def heights(word: tuple[int, ...]) -> tuple[int, ...]:
    """Compute every signed half discrepancy of an even-even word."""
    if len(word) % 2 or sum(word) % 2:
        raise ValueError('Half heights require even length and total')
    half_length, half_total = len(word) // 2, sum(word) // 2
    return tuple(
        sum(rotate(word, cut)[:half_length]) - half_total for cut in range(len(word))
    )


def cycle_values(
    word: tuple[int, ...],
    multiplier: int = 3,
    forcing: int = 1,
) -> tuple[Fraction, ...]:
    """Reconstruct each cyclic phase from its affine fixed-point equation."""
    conductor = 2 ** sum(word) - multiplier ** len(word)
    return tuple(
        Fraction(forcing * numerator(rotate(word, cut), multiplier), conductor)
        for cut in range(len(word))
    )


def residue(value: Fraction, modulus: int) -> int:
    """Reduce a rational with invertible denominator modulo the modulus."""
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def compositions(length: int, total: int) -> Iterator[tuple[int, ...]]:
    """Enumerate every positive composition using its internal cut points."""
    for cuts in combinations(range(1, total), length - 1):
        endpoints = (0, *cuts, total)
        yield tuple(endpoints[i + 1] - endpoints[i] for i in range(length))


def main() -> int:
    """Run the complete fixed controls and finite repetition checks."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    controls = (
        (3, 1, (1,), (2,)),
        (3, -1, (5, 7), (1, 2)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91), (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, (1, 3), (1, 4)),
        (5, 1, (13, 33, 83), (1, 1, 5)),
        (5, 1, (17, 43, 27), (1, 3, 3)),
        (3, 1, (-1,), (1,)),
        (3, 1, (-5, -7), (1, 2)),
        (3, 1, (-17, -25, -37, -55, -41, -61, -91), (1, 1, 1, 2, 1, 1, 4)),
    )
    for multiplier, forcing, values, word in controls:
        checker.check(
            'control values reconstructed',
            cycle_values(word, multiplier, forcing) == values,
        )
        checker.check('control primitive period', primitive_length(word) == len(word))
        checker.check(
            'control has coprime primitive totals', gcd(len(word), sum(word)) == 1
        )
        checker.check(
            'control states are distinct odd integers',
            len(set(values)) == len(values) and all(x % 2 for x in values),
        )
        for i, exponent in enumerate(word):
            checker.check(
                'control exact literal step',
                multiplier * values[i] + forcing
                == 2**exponent * values[(i + 1) % len(values)],
            )
        doubled = word * 2
        checker.check(
            'doubled control has zero half heights', set(heights(doubled)) == {0}
        )
        checker.check(
            'doubled control has unchanged primitive period',
            primitive_length(doubled) == len(word),
        )
        xs = cycle_values(doubled, multiplier, forcing)
        for i in range(len(word)):
            s, u = xs[i] + xs[i + len(word)], xs[i] - xs[i + len(word)]
            checker.check(
                'control coordinates are ordinary integers',
                s.denominator == u.denominator == 1 and u == 0,
            )
            checker.check(
                'control inverse odd lifts', residue(s + u, 4) == residue(s - u, 4) == 2
            )
        print(
            'control',
            multiplier,
            forcing,
            'primitive totals',
            (len(word), sum(word)),
            'doubled half heights {0}',
        )

    checked_presentations = 0
    words_checked = 0
    for length in range(1, 6):
        for word in product((1, 2, 3), repeat=length):
            words_checked += 1
            period = primitive_length(word)
            primitive = word[:period]
            primitive_total = sum(primitive)
            for cut in range(length):
                for repeats in range(1, 7):
                    presented = rotate(word, cut) * repeats
                    if len(presented) % 2 or sum(presented) % 2:
                        continue
                    checked_presentations += 1
                    profile = heights(presented)
                    multiplicity = len(presented) // period
                    if multiplicity % 2 == 0:
                        checker.check(
                            'even primitive multiplicity gives zero heights',
                            set(profile) == {0},
                        )
                    else:
                        checker.check(
                            'odd multiplicity preserves even primitive totals',
                            period % 2 == primitive_total % 2 == 0,
                        )
                        base = heights(rotate(primitive, cut % period))
                        checker.check(
                            'odd multiplicity retains primitive half profile',
                            profile == base * multiplicity,
                        )
    checker.check('complete small word domain', words_checked == 363)
    print(
        'repetition test:',
        words_checked,
        'words;',
        checked_presentations,
        'even-even rotated presentations',
    )

    counterfeit = (1, 2, 2, 2, 4, 1, 1, 1, 1, 1)
    xs, hs = cycle_values(counterfeit), heights(counterfeit)
    checker.check('counterfeit is primitive', primitive_length(counterfeit) == 10)
    checker.check(
        'counterfeit has changing absolute height',
        hs == (3, 3, 2, 1, 0, -3, -3, -2, -1, 0),
    )
    checker.check(
        'counterfeit is positive nonintegral',
        min(xs) > 10 and all(x.denominator == 499 for x in xs),
    )
    sums, differences = [], []
    for i, h in enumerate(hs):
        left, right = max(-h, 0), max(h, 0)
        s = 2**left * xs[i] + 2**right * xs[(i + 5) % 10]
        u = 2**left * xs[i] - 2**right * xs[(i + 5) % 10]
        sums.append(s)
        differences.append(u)
        checker.check(
            'counterfeit passes inverse 2-adic congruences',
            residue(s + u, 2 ** (left + 2)) == 2 ** (left + 1)
            and residue(s - u, 2 ** (right + 2)) == 2 ** (right + 1),
        )
        checker.check('counterfeit passes positivity', s > abs(u))
    checker.check(
        'counterfeit ordinary sum loop', sums == [163, 249, 189, 143, 108] * 2
    )
    checker.check(
        'counterfeit fails every ordinary difference lift',
        all(u.denominator == 499 for u in differences),
    )
    targets = tuple(compositions(5, 8))
    checker.check('complete half-target domain', len(targets) == 35)
    checker.check('no integral half target', all(numerator(v) % 13 for v in targets))
    print(
        'counterfeit: integral S, nonintegral U, all inverse congruences;'
        ' no integral target among 35 words'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
