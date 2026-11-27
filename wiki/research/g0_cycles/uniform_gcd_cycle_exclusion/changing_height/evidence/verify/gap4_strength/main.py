"""Exact finite diagnostics for the Gap 4 coverage and implication ruling.

No search for a Collatz countercycle is claimed. The universal deductions
are in the accompanying ruling. The checks use exact integers and Fractions,
retain their fixtures, write no files, and remain effective under python -O.
The repository evidence harness supplies argument parsing and the exit verdict.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Raise on a failed obligation, including under optimized Python."""
    if not condition:
        raise ArithmeticError(message)


def rotate(word: tuple[int, ...], i: int) -> tuple[int, ...]:
    """Rotate an exponent word by the given number of positions."""
    i %= len(word)
    return word[i:] + word[:i]


def period(word: tuple[int, ...]) -> int:
    """Find the primitive period of a nonempty word."""
    for p in range(1, len(word) + 1):
        if len(word) % p == 0 and word[:p] * (len(word) // p) == word:
            return p
    raise ArithmeticError('period not found')


def numerator(word: tuple[int, ...], multiplier: int = 3) -> int:
    """Compute the exact affine numerator for forcing one."""
    value, power = 0, 1
    for exponent in word:
        value = multiplier * value + power
        power *= 2**exponent
    return value


def phases(
    word: tuple[int, ...], multiplier: int = 3, forcing: int = 1
) -> tuple[Fraction, ...]:
    """Reconstruct every rational phase of the literal word."""
    delta = 2 ** sum(word) - multiplier ** len(word)
    require(delta != 0, 'nonzero conductor')
    return tuple(
        Fraction(forcing * numerator(rotate(word, i), multiplier), delta)
        for i in range(len(word))
    )


def half_heights(word: tuple[int, ...]) -> tuple[int, ...]:
    """Compute the half discrepancies when both totals are even."""
    k, a = len(word), sum(word)
    require(k % 2 == a % 2 == 0, 'integral half coordinates')
    return tuple(sum(rotate(word, i)[: k // 2]) - a // 2 for i in range(k))


def valuation(value: int) -> int:
    """Compute the binary valuation of a nonzero integer."""
    require(value != 0, 'nonzero valuation input')
    value = abs(value)
    return (value & -value).bit_length() - 1


def odd_part(value: int) -> int:
    """Remove the power of two from a positive integer."""
    return value // (value & -value)


def repetition_and_cells() -> dict[str, int]:
    """Check all balanced shifts and eligible repeated presentations."""
    primitive_words = presentations = 0
    for length in range(1, 6):
        for word in product((1, 2, 3), repeat=length):
            k, a = len(word), sum(word)
            g = gcd(k, a)
            actual = [r for r in range(1, k) if (r * a) % k == 0]
            expected = [j * k // g for j in range(1, g)]
            require(actual == expected, 'all eligible shifts')
            require((g % 2 == 0) == (k % 2 == a % 2 == 0), 'half-cell parity')
            if period(word) != k:
                continue
            primitive_words += 1
            for repeats in range(1, 7):
                displayed = word * repeats
                if len(displayed) % 2 or sum(displayed) % 2:
                    continue
                require(period(displayed) == k, 'repetition preserves primitive rank')
                for shift in range(k):
                    rotated = rotate(displayed, shift)
                    hs = half_heights(rotated)
                    if repeats % 2 == 0:
                        require(set(hs) == {0}, 'even repetition gives zero heights')
                    else:
                        require(
                            hs == half_heights(rotate(word, shift)) * repeats,
                            'odd repetition preserves primitive half heights',
                        )
                    presentations += 1
    return {'primitive_words': primitive_words, 'rotated_presentations': presentations}


def control_cycles() -> list[dict[str, tuple[int, ...] | list[int]]]:
    """Verify the literal signed, multiplier-five, and trivial cycles."""
    controls = (
        (3, -1, (5, 7), (1, 2)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91), (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, (1, 3), (1, 4)),
        (5, 1, (13, 33, 83), (1, 1, 5)),
        (5, 1, (17, 43, 27), (1, 3, 3)),
        (3, 1, (-1,), (1,)),
        (3, 1, (-5, -7), (1, 2)),
        (3, 1, (-17, -25, -37, -55, -41, -61, -91), (1, 1, 1, 2, 1, 1, 4)),
        (3, 1, (1,), (2,)),
    )
    result = []
    for multiplier, forcing, values, word in controls:
        require(phases(word, multiplier, forcing) == values, 'literal control phases')
        require(period(word) == len(word), 'primitive control')
        for i, value in enumerate(values):
            next_value = multiplier * value + forcing
            require(valuation(next_value) == word[i], 'control exact valuation')
            require(
                next_value == 2 ** word[i] * values[(i + 1) % len(values)],
                'control exact edge',
            )
        require(gcd(len(word), sum(word)) == 1, 'coprime control totals')
        for repeats in (2, 4, 6):
            require(
                set(half_heights(word * repeats)) == {0}, 'control half-height zero'
            )
        delta = 2 ** sum(word) - multiplier ** len(word)
        if multiplier == 3 and forcing == -1:
            require(delta < 0, 'positive minus-map cycles have negative conductor')
        if multiplier == 5:
            require(sum(word) > 2 * len(word), 'five-map positive slope')
        result.append(
            {
                'map': [multiplier, forcing],
                'values': values,
                'word': word,
                'totals': [len(word), sum(word)],
            }
        )
    return result


def unhandled_formal_cells() -> dict[str, object]:
    """Check the odd-gcd, coprime, and positive rational fixtures."""
    word = (1,) * 12 + (2, 3, 7)
    k, a = len(word), sum(word)
    require((k, a, gcd(k, a), period(word)) == (15, 24, 3, 15), 'odd-gcd fixture')
    require(
        sum(e > 1 for e in word) == 3, 'fixture is outside the at-most-two-block base'
    )
    require(3**k < 2**a < 4**k, 'odd-gcd positive nontrivial slope range')
    maxima = {}
    for shift in (5, 10):
        hs = [sum(rotate(word, i)[:shift]) - shift * a // k for i in range(k)]
        require(max(hs) > 2, 'both eligible shifts miss max-two hypothesis')
        maxima[shift] = max(hs)
    masses = []
    for i in range(k):
        rw = rotate(word, i)
        weights = [sum(rw[: 5 * j]) - 8 * j for j in range(3)]
        low = min(weights)
        masses.append(odd_part(sum(2 ** (b - low) for b in weights)))
    require(len(set(masses)) > 1, 'no constant odd mass in the only proper trace order')
    require(phases(word)[0].denominator > 1, 'odd-gcd fixture is not an integer source')

    k2, a2 = 306, 485
    require(gcd(k2, a2) == 1 and 2**a2 > 3**k2, 'coprime positive cell')
    coprime_checks = 0
    for shift in range(1, k2):
        least = (3**shift).bit_length()
        require(2 ** (least - 1) < 3**shift < 2**least, 'least split exponent')
        require(2 ** (a2 - least) < 3 ** (k2 - shift), 'complement split fails')
        coprime_checks += 1

    rational_word = (1, 1, 3)
    require(
        phases(rational_word) == (Fraction(19, 5), Fraction(31, 5), Fraction(49, 5)),
        'positive rational same-map control',
    )
    require(
        all(x.numerator % 2 and x.denominator % 2 for x in phases(rational_word)),
        'rational control phases are odd 2-adic units',
    )
    return {
        'odd_gcd_word': word,
        'odd_gcd_shift_maxima': maxima,
        'odd_trace_masses': sorted(set(masses)),
        'odd_gcd_denominator': phases(word)[0].denominator,
        'coprime_split_checks': coprime_checks,
        'rational_control': [str(x) for x in phases(rational_word)],
    }


def return_ring(
    alpha: tuple[int, ...], height: int, reversed_positions: set[int]
) -> Fraction:
    """Check the reconstructed source, return equations, and inverse phases."""
    t, a, b = len(alpha), sum(alpha), 2**height
    d, m = 2**a - 3**t, 2**a + 3**t
    require(d > 0 and len(reversed_positions) % 2 == 1, 'positive odd-reversal word')
    e, f, signs = [], [], []
    sign = 1
    for i, exponent in enumerate(alpha):
        signs.append(sign)
        if i in reversed_positions:
            require(exponent > height, 'positive physical reversal exponents')
            e.append(exponent + sign * height)
            f.append(exponent - sign * height)
            sign = -sign
        else:
            e.append(exponent)
            f.append(exponent)
    word = tuple(e + f)
    require(
        half_heights(word)
        == tuple(height * s for s in signs) + tuple(-height * s for s in signs),
        'reconstructed half heights',
    )
    xs = phases(word)
    g = gcd(b + 1, d) * gcd(b - 1, m)
    factor = (b * b - 1) // g
    require(g == gcd(b * b - 1, 2**a + b * 3**t), 'joint conductor gcd')
    starts = sorted((i + 1) % t for i in reversed_positions)
    run_lengths, totals, nums, returns, pairs = [], [], [], [], []
    for j, start in enumerate(starts):
        end = starts[(j + 1) % len(starts)]
        length = (end - start) % t or t
        block = rotate(alpha, start)[:length]
        total = sum(block)
        pair = (xs[start], xs[start + t])
        if signs[start] < 0:
            pair = pair[::-1]
        value = (pair[0] - pair[1]) / (factor * 2 ** (total - height))
        require(
            value > 0 and gcd(value.numerator * value.denominator, 6) == 1,
            'positive normalized unit',
        )
        require(
            all(value.denominator == x.denominator for x in xs),
            'same denominator as every original phase',
        )
        run_lengths.append(length)
        totals.append(total)
        nums.append(numerator(block))
        returns.append(value)
        pairs.append(pair)
    r = len(starts)
    for j in range(r):
        jm, jp = (j - 1) % r, (j + 1) % r
        require(
            2 ** (totals[j] + totals[jp]) * returns[jp]
            == 3 ** (run_lengths[jm] + run_lengths[j]) * returns[jm] + g * nums[j],
            'full cyclic normalized return equation',
        )
        small = (
            2 ** (totals[j] - height) * returns[j] + 3 ** run_lengths[jm] * returns[jm]
        ) / g
        large = (
            2 ** (totals[j] + height) * returns[j] + 3 ** run_lengths[jm] * returns[jm]
        ) / g
        require(pairs[j] == (large, small), 'both inverse source values')
        force = returns[j].denominator
        scaled = phases(word, forcing=force)
        require(
            all(x.denominator == 1 and x.numerator % 2 for x in scaled),
            'denominator-cleared forcing control',
        )
    return returns[0]


def finite_return_rings() -> dict[str, int | str]:
    """Check the complete declared finite domain of normalized return rings."""
    count = 0
    for t in range(1, 5):
        for alpha in product((1, 2, 3, 4), repeat=t):
            if 2 ** sum(alpha) <= 3**t:
                continue
            for height in range(1, 4):
                for mask in range(1, 2**t):
                    positions = {i for i in range(t) if mask & (1 << i)}
                    if len(positions) % 2 == 0 or any(
                        alpha[i] <= height for i in positions
                    ):
                        continue
                    return_ring(alpha, height, positions)
                    count += 1
    value = return_ring((1, 1, 3), 2, {2})
    require(value == Fraction(19, 59), 'forcing-one versus forcing-59 boundary')
    return {'complete_parameter_cases': count, 'forcing_one_control_return': str(value)}


def main() -> int:
    """Run every finite diagnostic and enforce the evidence exit verdict."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    # Negative self-test: a failed obligation must remain effective under -O.
    try:
        require(False, 'planted failure')
    except ArithmeticError:
        pass
    else:
        raise RuntimeError('checker did not fail')
    result = {
        'presentations': repetition_and_cells(),
        'controls': control_cycles(),
        'unhandled_formal_cells': unhandled_formal_cells(),
        'return_rings': finite_return_rings(),
    }
    print(json.dumps(result, indent=2))
    checker.check(
        'complete presentation domain',
        result['presentations']
        == {'primitive_words': 345, 'rotated_presentations': 5121},
    )
    checker.check('all nine literal cycles', len(result['controls']) == 9)
    checker.check(
        'complete coprime split domain',
        result['unhandled_formal_cells']['coprime_split_checks'] == 305,
    )
    checker.check(
        'complete normalized return-ring domain',
        result['return_rings']['complete_parameter_cases'] == 2461,
    )
    print('Finite diagnostics only; no open implication is certified.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
