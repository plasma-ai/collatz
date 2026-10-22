"""Exact finite controls for the nonlocal phase and count selectors.

From the repository root: uv run --no-sync python <this path>.
Stdlib and tools only, no writes; full and --quick have the same scope.
Normally finishes in seconds to tens of seconds. Checks all 17 inherited
small positive events, ten maximal lift-one events, six unbounded-lift
samples, all six signed parent controls, a new segment beyond L886's halo,
24 whole-future-pd count-crossing completions, all length-1..16 windows
in 128 actual 96-step prefixes, and bounded backward contexts on 510
actual squares. No infinite recurrence, source constant or DEEP exclusion
is computationally certified. The signed controls' INFINITE products
diverge; only their exact finite correction products are used.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def step(value: int) -> int:
    """Apply the actual shortcut branch."""
    return (3 * value + 1) // 2 if value % 2 else value // 2


def orbit(seed: int, length: int) -> list[int]:
    """Keep the literal endpoints of a finite positive orbit."""
    values = [seed]
    for _ in range(length):
        values.append(step(values[-1]))
    return values


def to_one(seed: int, cap: int = 200000) -> list[int]:
    """The cap is a failure guard, never an absence certificate."""
    values = [seed]
    while values[-1] != 1 and len(values) <= cap:
        values.append(step(values[-1]))
    if values[-1] != 1:
        raise RuntimeError('the retained control did not reach one within its cap')
    return values


def depth(value: int) -> int:
    """Compute v2(value+1) exactly."""
    return ((value + 1) & -(value + 1)).bit_length() - 1


def valuation(value: int) -> int:
    """Compute v2 of a nonzero signed difference."""
    if not value:
        raise ValueError('zero difference has no finite agreement length')
    value = abs(value)
    return (value & -value).bit_length() - 1


def carry(word: tuple[int, ...]) -> int:
    """Compose the word carry independently of endpoint subtraction."""
    result = 0
    for i, bit in enumerate(word):
        result = 3**bit * result + bit * (1 << i)
    return result


def mechanical(length: int, weight: int) -> tuple[int, ...]:
    """Match the canonical one-position convention in L886."""
    positions = {i * length // weight for i in range(weight)}
    return tuple(int(i in positions) for i in range(length))


def first_pd_odd(values: list[int], start: int) -> int:
    """Use the complete trace to 1 and its known 1,2 tail."""
    if values[-1] != 1:
        raise ValueError('full-future pd test requires the certified cycle entry')
    largest = 3 - 2 * (len(values) - 1)
    result = None
    for t in range(len(values) - 1, start - 1, -1):
        d = depth(values[t])
        score = 3 * d - 2 * t
        largest = max(largest, score)
        if values[t] % 2 and d <= 3 and score == largest:
            result = t
    if result is None:
        raise RuntimeError('no retained shallow odd pd base')
    return result


def phase_data(values: list[int], start: int, p: int, q: int) -> tuple:
    """Retain physical time, finite product, winding and parity agreement."""
    odds = [t for t in range(start, len(values)) if values[t] % 2]
    if len(odds) <= q or odds[0] != start:
        raise ValueError('the actual trace does not cover the requested odd pair')
    end = odds[q]
    length = end - start
    word = tuple(x % 2 for x in values[start:end])
    cp = carry(word)
    correction = Fraction((1 << length) * values[end], 3**q * values[start])
    folded = Fraction((1 << length) * values[end], (1 << p) * values[start])
    difference = values[end] - values[start]
    match = valuation(difference) if difference else None
    identity = (
        sum(word) == q
        and (1 << length) * values[end] == 3**q * values[start] + cp
        and correction == 1 + Fraction(cp, 3**q * values[start])
        and folded == Fraction(3**q, 1 << p) * correction
    )
    if match is not None:
        if end + match >= len(values):
            raise ValueError('trace ends before the first disagreement')
        identity &= all(
            values[start + j] % 2 == values[end + j] % 2 for j in range(match)
        )
        identity &= values[start + match] % 2 != values[end + match] % 2
    return end, length, correction, folded, match, identity


def check_signed_phases(checks: Checker, inherited: dict, cases: dict) -> None:
    """Test genuinely later phase pairs on all six signed parent controls."""
    identities = pins = corrections = pd = True
    for old, expected in zip(
        inherited['signed_parents'], cases['signed_phase_rows'], strict=True
    ):
        r, lift = old['r'], old['lift']
        seed, rem = divmod(1568693 + (1 << (19 * r)) * lift, -7153)
        if rem or seed <= 0:
            raise ArithmeticError('invalid inherited signed realizer')
        values = to_one(seed)
        start = first_pd_odd(values, 19 * r)
        end, length, correction, folded, match, identity = phase_data(
            values, start, 1054, 665
        )
        identities &= identity and len(values) - 1 == old['first_one']
        observed = [r, start, end, length, length - 1054, match]
        pins &= observed == expected
        corrections &= 1 < correction < Fraction(2**20 + 1, 2**20)
        corrections &= Fraction(999, 1000) < folded < Fraction(1001, 1000)
        corrections &= min(values[start : end + 1]).bit_length() >= 5488
        pd &= depth(values[start]) <= 3 and all(
            3 * depth(value) - 2 * t <= 3 * depth(values[start]) - 2 * start
            for t, value in enumerate(values)
            if t >= start
        )
    checks.check(
        'six nonlocal signed phase pairs retain exact products and odd clocks',
        identities,
    )
    checks.check(
        'all six physical gaps, windings and first mismatches match retained rows', pins
    )
    checks.check(
        'tiny finite corrections coexist with nonzero winding and short matches',
        corrections,
    )
    checks.check(
        'each chosen signed-control base is pd against its entire actual future', pd
    )


def after_event(seed: int, end: int, odd_gap: int) -> tuple[list[int], int]:
    """Continue the same orbit after the old event, with enough future data."""
    values = orbit(seed, end)
    while values[-1] % 2 == 0:
        values.append(step(values[-1]))
    start = len(values) - 1
    seen = 0
    while seen <= odd_gap or len(values) < start + 2 * odd_gap + 32:
        seen += values[-1] % 2
        values.append(step(values[-1]))
        if len(values) > end + 100000:
            raise RuntimeError('finite continuation cap')
    # First mismatches near the cycle may need a few additional letters.
    values.extend(orbit(values[-1], 32)[1:])
    return values, start


def check_other_controls(checks: Checker, inherited: dict) -> None:
    """Keep every mandatory family in the selector's actual finite domain."""
    examples = []
    for r in range(2, 9):
        for lift in range(1, 13):
            numerator = 23 + (1 << (5 * r)) * lift
            if numerator % 5 == 0:
                examples.append((numerator // 5, 5 * r, False))
    checks.check(
        'all 17 inherited small positive events enter the phase test',
        len(examples) == 17,
    )
    for row in inherited['positive_return_census']:
        r = row['r']
        examples.append(((23 + (1 << (5 * r))) // 5, 5 * r, True))
    for r in (1, 5):
        for multiple in (1, 17, 10**6):
            lift = 1 + 10 * multiple
            examples.append(((23 + (1 << (5 * r)) * lift) // 5, 5 * r, True))
    good = maximal = True
    word = (1, 1, 0, 1, 0)
    for seed, end, is_maximal in examples:
        values, start = after_event(seed, end, 12)
        good &= tuple(x % 2 for x in values[:end]) == word * (end // 5)
        good &= phase_data(values, start, 19, 12)[-1]
        if is_maximal:
            maximal &= values[end] % 2 == 0
            maximal &= valuation(5 * seed - 23) == end
    checks.check(
        '33 positive old events keep literal prefixes and exact later phase identities',
        good and len(examples) == 33,
    )
    checks.check(
        'maximal lift-one and unbounded-lift samples exit at the exact old endpoint',
        maximal,
    )

    a, k, r, halo = 1054, 665, 3, 131
    word = mechanical(a, k)
    cp, delta = carry(word), (1 << a) - 3**k
    modulus = 1 << (r * a)
    old_seed = cp * pow(delta, -1, modulus) % modulus + modulus
    seed = (1 << halo) * old_seed
    right = r * a + 2 * halo
    values, start = after_event(seed, right + 1, 665)
    data = phase_data(values, start, 1054, 665)
    exponent = a // 2 - 9 - 2 * halo
    certificate = (
        exponent >= 0
        and (1 << exponent) >= 2160 * 2 * (3 * (a + halo)) ** 15
        and (1 << (a - 2)) <= 3**k <= (1 << (a + 2))
        and tuple(x % 2 for x in values[halo : halo + r * a]) == word * r
        and abs((delta * old_seed - cp) // modulus) > 1
    )
    checks.check(
        'the L886 control retains its actual range and old-lift regime', certificate
    )
    checks.check(
        'the new L886 phase pair lies strictly beyond the forbidden halo',
        start > right and data[-1],
    )


def check_crossings(checks: Checker, cases: dict) -> None:
    """Construct actual finite profiles and certify their entire-future pd point."""
    guards = pd = jumps = large = True
    count = 0
    for period, lower_weight in cases['crossing_cells']:
        p, k = period, lower_weight
        guards &= 3**k < 1 << p < 3 ** (k + 1)
        word = (1,) * (k + 1) + (0,) * (p - k)
        cp, weight = carry(word), sum(word)
        for extra in (0, 1, 7, 31):
            total = len(word) + 3 * weight + extra
            seed = -cp * pow(3**weight, -1, 1 << total) % (1 << total)
            values = orbit(seed, total)
            bits = tuple(x % 2 for x in values[:-1])
            guards &= 0 < seed < 1 << total
            guards &= bits == word + (0,) * (total - len(word))
            guards &= (sum(bits[:p]), sum(bits[1 : p + 1])) == (k + 1, k)
            pd &= depth(values[k]) == 1 and all(
                3 * depth(values[t]) - 2 * t <= 3 - 2 * k for t in range(k, total + 1)
            )
            pd &= (values[-1] + 1) ** 3 <= 1 << (2 * (total - k) + 3)
            pd &= 1 <= values[-1] <= 3**weight
            first, second = values[p] - values[0], values[p + 1] - values[1]
            jumps &= first > 0 > second and first % 2 == 1
            jumps &= 2 * second == first - 2 * values[0] - 1
            large &= abs(first) > 1 << p and abs(second) > 1 << p
            count += 1
    checks.check(
        '24 critical count crossings are literal positive integer realizations',
        guards and count == 24,
    )
    checks.check(
        'all 24 depth-one checkpoints have a whole-future pd certificate',
        pd and 27 < 32,
    )
    checks.check('crossings jump across zero with opposite-parity endpoints', jumps)
    checks.check(
        'each retained crossing misses the bound-one value scale on both sides', large
    )


def check_plateaus_and_contexts(checks: Checker) -> None:
    """Check the physical count identity and the bounded-context odd-rank guard."""
    plateau = resets = True
    for seed in range(1, 129):
        values = orbit(seed, 96)
        bits = [x % 2 for x in values[:-1]]
        sums = [0]
        for bit in bits:
            sums.append(sums[-1] + bit)
        for p in range(1, 17):
            counts = [sums[t + p] - sums[t] for t in range(97 - p)]
            for t in range(97 - 2 * p):
                flat = all(counts[t + j] == counts[t] for j in range(p + 1))
                square = bits[t : t + p] == bits[t + p : t + 2 * p]
                plateau &= flat == square
            for t in range(96 - p):
                delta = counts[t + 1] - counts[t]
                gap, next_gap = (
                    values[t + p] - values[t],
                    values[t + p + 1] - values[t + 1],
                )
                resets &= delta == bits[t + p] - bits[t]
                if delta == -1:
                    resets &= gap % 2 == 1 and 2 * next_gap == gap - 2 * values[t] - 1
                elif delta == 1:
                    resets &= (
                        gap % 2 == 1 and 2 * next_gap == 3 * gap + 2 * values[t] + 1
                    )
                else:
                    resets &= 2 * next_gap == 3 ** bits[t] * gap
    checks.check(
        'every tested physical plateau is exactly the corresponding actual square',
        plateau,
    )
    checks.check(
        'all matched and mismatched branches retain the signed reset terms', resets
    )

    actual = rank = True
    words = 0
    for p in range(1, 9):
        for word in product((0, 1), repeat=p):
            whole = word * 2
            modulus = 1 << (2 * p)
            seed = (
                -carry(whole) * pow(3 ** sum(whole), -1, modulus) % modulus or modulus
            )
            values = orbit(seed, 2 * p)
            actual &= tuple(x % 2 for x in values[:-1]) == whole
            for a in range(min(4, p - 1) + 1):
                for b in range(min(4, p - 1) + 1):
                    if values[a] % 2 and values[p + b] % 2:
                        ka, kb = sum(word[:a]), sum(word[:b])
                        rank &= (ka == kb) == (a == b)
                        q = sum(whole[a : p + b])
                        rank &= sum(word) == q + ka - kb
            words += 1
    checks.check(
        '510 actual squares test bounded backward odd-rank synchronization',
        actual and rank and words == 510,
    )


def run_checks(checks: Checker) -> None:
    """Allow the owning evidence entry point to aggregate this probe."""
    inherited = json.loads((HERE.parent / 'assets/control_cases.json').read_text())
    cases = json.loads((HERE / 'assets/cases.json').read_text())
    check_signed_phases(checks, inherited, cases)
    check_other_controls(checks, inherited)
    check_crossings(checks, cases)
    check_plateaus_and_contexts(checks)


def main() -> int:
    """Run the complete finite scope with optimization-safe failure exits."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    run_checks(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
