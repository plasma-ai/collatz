"""Exact controls for nonlocal DEEP supply; default and --quick agree.

Run from the repository root with uv run --no-sync python and this path.
Stdlib and tools only; writes no files; normally finishes in seconds to tens
of seconds.
Checks parity cylinders through length 10; complete future bound-one repeated
power censuses on ten specified 11010 controls; six retained signed realizers;
the exact L886 halo-range certificate; actual forward carry products for
64 seeds through length 16; and 37 deep-run pairs in five positive finite
pd completions. A finite convergence cap is an exit-determining guard,
not a certificate of absence. No divergent orbit or infinite supplier is
tested. Also checks all 221 pairs in those completions, exact run splicing,
seven inverse-height positive pd controls, and primitive normalization on
all 17 positive, six signed and the large L886 old-event controls.
Also runs nonlocal_returns/main.py: exact phase-return controls, 24 positive
count crossings with whole-future pd certificates, physical plateau and
signed reset identities, and bounded backward-context guards.
Also runs count_returns/main.py: full count-excursion carry transport,
40 whole-future-pd completions, physical forward retiming and all mandatory
old-event controls, including selections strictly beyond the L886 halo.
Also runs drift_records/main.py: whole-future-pd finite completions,
fixed-seed height bounds, a complete coded-prefix power census, and
finite-horizon drift records on all mandatory old-event controls.
Also runs translated_returns/main.py: nonperiodic carry differences,
variable-degree coded positive completions, exact nonzero residuals and
affine resonances on every mandatory old-event control.
Also runs discovery_comparison/main.py: finite rational companions, prime
births and the reciprocal coordinate on every mandatory old-event control.
The source's qualitative constants are not computed.
"""

from __future__ import annotations

import json
import runpy
from fractions import Fraction
from itertools import pairwise
from math import gcd
from pathlib import Path
from typing import NamedTuple

from tools import Checker, evidence_parser


def step(value: int) -> int:
    """Take the actual positive shortcut branch."""
    return (3 * value + 1) // 2 if value % 2 else value // 2


def orbit(seed: int, length: int) -> list[int]:
    """Retain a finite actual orbit including its endpoint."""
    values = [seed]
    for _ in range(length):
        values.append(step(values[-1]))
    return values


def carry(word: tuple[int, ...]) -> int:
    """Compose the literal branch word's affine carry."""
    result = 0
    for i, bit in enumerate(word):
        result = 3**bit * result + bit * (1 << i)
    return result


def mechanical(length: int, weight: int) -> tuple[int, ...]:
    """Use the canonical one-position convention of the claims."""
    positions = {i * length // weight for i in range(weight)}
    return tuple(int(i in positions) for i in range(length))


def depth(value: int) -> int:
    """Return the valuation of the positive successor."""
    successor = value + 1
    return (successor & -successor).bit_length() - 1


def rough_core(value: int) -> int:
    """Remove all factors of three from a positive odd core."""
    if value <= 0 or value % 2 == 0:
        raise ValueError('the core must be positive and odd')
    while value % 3 == 0:
        value //= 3
    return value


def to_one(seed: int, cap: int) -> list[int]:
    """Reach the first one, failing rather than interpreting a timeout."""
    values = [seed]
    while values[-1] != 1 and len(values) <= cap:
        values.append(step(values[-1]))
    if values[-1] != 1:
        raise RuntimeError('the declared convergence cap was exhausted')
    return values


class RunBridge(NamedTuple):
    """Literal actual data; deposit and endpoint difference are independent."""

    length: int
    weight: int
    deposit: int
    height: int
    lower: int
    common: int
    core_left: int
    core_right: int
    cofactor: int
    minimum: int
    charge: Fraction


def run_starts(values: list[int]) -> list[int]:
    """List maximal odd-run starts present in the retained actual trace."""
    return [
        t for t, x in enumerate(values) if x % 2 and (t == 0 or values[t - 1] % 2 == 0)
    ]


def run_bridge(values: list[int], left: int, right: int) -> RunBridge:
    """Compose a separator independently of the endpoint subtraction."""
    d, next_d = depth(values[left]), depth(values[right])
    word = tuple(x % 2 for x in values[left + d : right])
    if not d or not next_d or not word or word[0] or word[-1]:
        raise ValueError('the specified pair does not have a run separator')
    m, next_m = (values[left] + 1) >> d, (values[right] + 1) >> next_d
    length, weight = len(word), sum(word)
    q = carry(word) + (1 << length) - 3**weight
    height, lower = (1 << (length + next_d)) * next_m, 3 ** (weight + d) * m
    common = gcd(height, lower)
    cofactor, remainder = divmod(
        rough_core(m) * rough_core(next_m), rough_core(common) ** 2
    )
    if remainder:
        raise ArithmeticError('primitive cofactors must have integral product')
    return RunBridge(
        length,
        weight,
        q,
        height,
        lower,
        common,
        m,
        next_m,
        cofactor,
        min(values[left + d : right]),
        Fraction(q, height),
    )


def primitive_identity(data: RunBridge) -> bool:
    """Check exact outside-S factors without assuming that they are small."""
    left, right = rough_core(data.core_left), rough_core(data.core_right)
    common = gcd(left, right)
    return (
        data.height - data.lower == data.deposit > 0
        and data.common % 2 == 1
        and rough_core(data.common) == common
        and data.cofactor == (left // common) * (right // common)
        and gcd(left // common, right // common) == 1
        and gcd(data.height // data.common, data.lower // data.common) == 1
    )


def full_pd_at_one(values: list[int], time: int) -> bool:
    """Check pd on a control reaching 1, including its entire 1,2 tail."""
    if values[-1] != 1:
        raise ValueError('this finite pd checker requires the known terminal cycle')
    score = 3 * depth(values[time]) - 2 * time
    # Beyond first 1 the largest absolute score occurs at that first 1.
    return all(3 * depth(x) - 2 * t <= score for t, x in enumerate(values) if t >= time)


def check_cylinders(checks: Checker) -> None:
    """Test bijection and two failures of a proposed value-return rule."""
    good = True
    count = 0
    for length in range(1, 11):
        codes = set()
        for seed in range(1 << length, 1 << (length + 1)):
            codes.add(tuple(x % 2 for x in orbit(seed, length)[:-1]))
            count += 1
        good &= len(codes) == 1 << length
    checks.check(
        '2046 parity cylinders in complete residue intervals', good and count == 2046
    )
    values = orbit(7, 4)
    checks.check(
        'same one-letter cylinder does not match the actual return lag',
        values[0] % 2 == values[2] % 2
        and tuple(x % 2 for x in values[:2]) != tuple(x % 2 for x in values[2:4]),
    )
    values = orbit(31, 5)
    checks.check(
        'a lift-minus-one fifth power can have square lift minus eight',
        all(x % 2 for x in values[:5])
        and (-values[0] - 1) // (1 << 5) == -1
        and (values[0] - values[1]) // 2 == -8,
    )


def return_census(
    seed: int, old_end: int
) -> tuple[int, int, list[list[int]], list[list[int]]]:
    """Enumerate all future repeated powers with absolute lift one.

    A nonzero s-copy lift has 2^((s-1)B) <= |x_t-x_(t+B)| < max(x).
    The complete convergent orbit bounds (s-1)B and hence the full span sB
    by twice floor(log_2(max(x))). After first reaching one, the alternating
    two-cycle has only zero-lift repeated powers. Extend that cycle to cover
    every repeated power starting before entry and ending after it.
    """
    values = to_one(seed, 10000)
    first_one = len(values) - 1
    ceiling = max(values).bit_length() - 1
    for _ in range(2 * ceiling):
        values.append(step(values[-1]))
    bits = [value % 2 for value in values[:-1]]
    events, powers = [], []
    for period in range(1, ceiling + 1):
        common = 0
        for start in range(len(bits) - period - 1, old_end - 1, -1):
            common = common + 1 if bits[start] == bits[start + period] else 0
            if common < period or start >= first_one:
                continue
            difference = values[start] - values[start + period]
            lift, remainder = divmod(difference, 1 << period)
            if remainder:
                raise ArithmeticError('an actual square has a nonintegral lift')
            if 0 < abs(lift) <= 1:
                events.append(
                    [
                        start,
                        period,
                        lift,
                        sum(bits[start : start + period]),
                        values[start],
                    ]
                )
            magnitude = abs(lift)
            if not magnitude or magnitude & (magnitude - 1):
                continue
            exponent = magnitude.bit_length() - 1
            if exponent % period:
                continue
            copies = 2 + exponent // period
            if common < (copies - 1) * period:
                continue
            sign = 1 if lift > 0 else -1
            word = tuple(bits[start : start + period])
            delta = (1 << period) - 3 ** sum(word)
            if delta * values[start] - carry(word) != sign * (1 << (copies * period)):
                raise ArithmeticError('the retained repeated-power lift is incorrect')
            powers.append([start, period, copies, sign, sum(word), values[start]])
    return first_one, ceiling, sorted(events), sorted(powers)


def check_returns(checks: Checker, cases: dict) -> None:
    """Check the complete finite-tail census and its absence witness."""
    guards = census = power_census = True
    total = power_total = 0
    power_cases = {case['r']: case['events'] for case in cases['positive_power_census']}
    for case in cases['positive_return_census']:
        repetitions = case['r']
        seed, remainder = divmod(23 + 32**repetitions, 5)
        values = orbit(seed, 5 * repetitions + 1)
        bits = tuple(value % 2 for value in values[:-1])
        guards &= remainder == 0 and bits[:-1] == (1, 1, 0, 1, 0) * repetitions
        guards &= bits[-1] == 0 and (5 * seed - 23) // (1 << (5 * repetitions)) == 1
        first, ceiling, events, powers = return_census(seed, 5 * repetitions)
        census &= (first, ceiling, events) == (
            case['first_one'],
            case['period_ceiling'],
            case['events'],
        )
        power_census &= powers == power_cases[repetitions]
        total += len(events)
        power_total += len(powers)
    checks.check('ten literal maximal 11010 powers with lift one', guards)
    checks.check(
        'complete future square census agrees with every retained row',
        census and total == 25,
    )
    checks.check(
        'complete future repeated-power census agrees with all 51 rows',
        power_census and power_total == 51,
    )
    case = next(row for row in cases['positive_return_census'] if row['r'] == 33)
    checks.check(
        'r=33 has no later nonzero bound-one square of positive weight',
        case['events'] == [[717, 1, 1, 0, 4]],
    )
    checks.check(
        'r=33 has only zero-weight bound-one powers at every repetition',
        power_cases[33]
        == [
            [719 - copies, 1, copies, 1, 0, 1 << copies] for copies in range(15, 1, -1)
        ],
    )


def check_signed(checks: Checker, cases: dict) -> None:
    """Check every retained signed parent, full tail and actual context."""
    word, left, right = mechanical(19, 12), mechanical(11, 7), mechanical(8, 5)
    good = contexts = tail = True
    cp, delta = carry(word), (1 << 19) - 3**12
    good &= (cp, delta) == (1568693, -7153)
    for case in cases['signed_parents']:
        repetitions, lift = case['r'], case['lift']
        old_end, agreement = 19 * repetitions, 19 * repetitions + case['depth']
        seed, remainder = divmod(cp + (1 << old_end) * lift, delta)
        good &= remainder == 0 and seed > 0
        values = to_one(seed, 200000)
        bits = tuple(value % 2 for value in values[: agreement + 20])
        good &= all(bits[i] == word[i % 19] for i in range(agreement))
        good &= bits[agreement] != word[agreement % 19]
        good &= delta * values[old_end] - cp == 3 ** (12 * repetitions) * lift
        contexts &= (bits[old_end : old_end + 11] == left) == case['left_next']
        contexts &= (bits[old_end : old_end + 8] == right) == case['right_next']
        tail &= len(values) - 1 == case['first_one']
        tail &= max(values).bit_length() == case['peak_bits']
        good &= (repetitions - 1) * 19 + 1 > 21
    checks.check(
        'six signed parents retain actual words, lifts and long addresses', good
    )
    checks.check('six canonical-parent continuation flags remain exact', contexts)
    checks.check(
        'six complete positive tails reach one with the retained heights', tail
    )


def check_halo_range(checks: Checker) -> None:
    """Keep L886's large control in its actual range and lift regime."""
    length, weight, repetitions, halo, bound = 1054, 665, 3, 131, 1
    word = mechanical(length, weight)
    cp, delta = carry(word), (1 << length) - 3**weight
    modulus = 1 << (repetitions * length)
    seed = cp * pow(delta, -1, modulus) % modulus + modulus
    old_lift, remainder = divmod(delta * seed - cp, modulus)
    values = orbit((1 << halo) * seed, repetitions * length + 2 * halo)
    bits = tuple(value % 2 for value in values[:-1])
    exponent = length // 2 - 9 - 2 * halo
    checks.check(
        'the L886 large event satisfies its actual halo certificate',
        length >= 36
        and repetitions >= 3
        and exponent >= 0
        and (1 << (length - 2)) <= 3**weight <= (1 << (length + 2))
        and (1 << exponent) >= 2160 * (bound + 1) * (3 * (length + halo)) ** 15
        and bits[halo : halo + repetitions * length] == word * repetitions,
    )
    checks.check(
        'its old lift is outside the two-small-lift hypothesis at C=1',
        remainder == 0 and abs(old_lift) > bound,
    )


def normalized_bridges(
    seed: int, word: tuple[int, ...], copies: int
) -> tuple[bool, int]:
    """Check the relative-defect inequality on every listed actual bridge."""
    a, k, cp = len(word), sum(word), carry(word)
    delta = (1 << a) - 3**k
    old_end = copies * a
    y, remainder = divmod(delta * seed - cp, 1 << old_end)
    if remainder or not y:
        raise ArithmeticError('the old event requires a nonzero integer lift')
    values = orbit(seed, old_end + 13 + 26)
    bits = tuple(value % 2 for value in values[:-1])
    good, count = bits[:old_end] == word * copies, 0
    for ell in (0, 1, 3, 13):
        bridge = bits[old_end : old_end + ell]
        j, ch = sum(bridge), carry(bridge)
        eta = Fraction(ch, 3**j * values[old_end])
        for b in (1, 2, 5, 13):
            start = old_end + ell
            new_word = bits[start : start + b]
            n, cn = sum(new_word), carry(new_word)
            new_delta = (1 << b) - 3**n
            for s in (1, 2):
                if bits[start : start + s * b] != new_word * s:
                    continue
                z, remainder = divmod(new_delta * values[start] - cn, 1 << (s * b))
                if remainder:
                    raise ArithmeticError(
                        'the later actual power has a nonintegral lift'
                    )
                if not z:
                    continue
                defect = (
                    new_delta * 3**j * cp
                    + delta * new_delta * ch
                    - delta * (1 << ell) * cn
                )
                height = max(
                    abs(z) * (1 << (ell + s * b)) * max(1 << a, 3**k),
                    abs(y) * 3 ** (j + copies * k) * max(1 << b, 3**n),
                )
                a0, b0 = (
                    Fraction(cp, 3 ** (copies * k) * abs(y)),
                    Fraction(cn, (1 << (s * b)) * abs(z)),
                )
                good &= (
                    defect
                    == delta * (1 << (ell + s * b)) * z
                    - new_delta * 3 ** (j + copies * k) * y
                )
                good &= Fraction(abs(defect), height) <= a0 + b0 + (1 + a0) * eta
                count += 1
    return good, count


def check_normalized_bridges(checks: Checker, cases: dict) -> None:
    """Test all retained small positive lifts and all six signed parents."""
    good = True
    events = bridges = 0
    for copies in range(2, 9):
        for y in range(1, 13):
            seed, remainder = divmod(23 + (1 << (5 * copies)) * y, 5)
            if remainder:
                continue
            valid, count = normalized_bridges(seed, (1, 1, 0, 1, 0), copies)
            good &= valid
            events += 1
            bridges += count
    for case in cases['signed_parents']:
        word = mechanical(19, 12)
        seed = (1568693 + (1 << (19 * case['r'])) * case['lift']) // -7153
        valid, count = normalized_bridges(seed, word, case['r'])
        good &= valid
        events += 1
        bridges += count
    checks.check(
        'relative bridge defect on all 17 positive and six signed controls',
        good and events == 23 and bridges >= 368,
    )


def check_products(checks: Checker) -> None:
    """Compare actual step products and independently composed carries."""
    ordinary = shifted = bounds = True
    count = 0
    for seed in range(1, 65):
        values = orbit(seed, 16)
        product_odd = product_even = Fraction(1)
        even_sum = Fraction(0)
        for length, value in enumerate(values[:-1], start=1):
            if value % 2:
                product_odd *= Fraction(3 * value + 1, 3 * value)
            else:
                product_even *= Fraction(value + 2, value + 1)
                even_sum += Fraction(1, value + 1)
            word = tuple(x % 2 for x in values[:length])
            ones, cp = sum(word), carry(word)
            q = cp + (1 << length) - 3**ones
            ordinary &= product_odd == 1 + Fraction(cp, 3**ones * seed)
            shifted &= product_even == 1 + Fraction(q, 3**ones * (seed + 1))
            chi = 1 - 1 / product_even
            shifted &= chi == Fraction(q, (1 << length) * (values[length] + 1))
            bounds &= 0 <= chi <= even_sum
            count += 1
    checks.check(
        '1024 actual odd-step product and carry identities', ordinary and count == 1024
    )
    checks.check(
        '1024 shifted-coordinate identities and positive charge bounds',
        shifted and bounds,
    )


def check_deep_cores(checks: Checker, cases: dict) -> None:
    """Test the joint core-charge proposal on whole-future pd controls."""
    actual = pd = pairs = charge = primitive = True
    count = all_count = 0
    all_pairs = all_charges = True
    seeds = []
    for size in cases['padded_prefix_counts']:
        word: list[int] = []
        starts, checkpoints = [], []
        for j in range(1, size + 1):
            checkpoints.append(len(word))
            word.extend((1, 1, 1, 0) * (2 * j))
            starts.append(len(word))
            word.extend((1,) * (j + 3) + (0,))
        length, ones = len(word), sum(word)
        total = length + 3 * ones
        modulus = 1 << total
        seed = -carry(tuple(word)) * pow(3**ones, -1, modulus) % modulus
        seeds.append(seed)
        values = orbit(seed, total)
        actual &= 0 < seed < modulus
        actual &= tuple(value % 2 for value in values[:-1]) == tuple(word) + (0,) * (
            3 * ones
        )
        depths = [depth(value) for value in values]
        for p in checkpoints:
            pd &= depths[p] == 3
            pd &= all(
                3 * depths[t] - 2 * t <= 3 * depths[p] - 2 * p
                for t in range(p, total + 1)
            )
            # T^k(q)+1 <= (3/2)^k(q+1), followed by cubing,
            # controls EVERY later score because 27 < 32.
            pd &= (values[-1] + 1) ** 3 <= 1 << (2 * (total - p) + 3 * depths[p])
        for j in range(size - 1):
            d, next_d = j + 4, j + 5
            end, next_start = starts[j] + d, starts[j + 1]
            bridge = tuple(word[end:next_start])
            ell, weight = len(bridge), sum(bridge)
            m = (values[starts[j]] + 1) // (1 << d)
            next_m = (values[next_start] + 1) // (1 << next_d)
            height = (1 << (ell + next_d)) * next_m
            q = carry(bridge) + (1 << ell) - 3**weight
            pairs &= depths[starts[j]] == d and depths[next_start] == next_d
            pairs &= (
                bridge[0] == bridge[-1] == 0 and end <= checkpoints[j + 1] < next_start
            )
            pairs &= height - 3 ** (weight + d) * m == q > 0
            primitive &= gcd(height, 3 ** (weight + d) * m) == 1
            charge &= rough_core(m) * rough_core(next_m) * q > height
            chi = Fraction(q, height)
            even_sum = sum(
                (
                    Fraction(1, values[i] + 1)
                    for i in range(end, next_start)
                    if values[i] % 2 == 0
                ),
                Fraction(0),
            )
            charge &= Fraction(1, 3**d * m + 1) <= chi <= even_sum
            count += 1
        for i, left in enumerate(starts):
            for right in starts[i + 1 :]:
                data = run_bridge(values, left, right)
                all_pairs &= primitive_identity(data)
                all_charges &= data.cofactor * data.deposit > data.height
                all_count += 1
    checks.check(
        'five distinct positive padded completions and all actual branch guards',
        actual and len(set(seeds)) == 5,
    )
    checks.check(
        'all chosen shallow checkpoints have a whole-future pd certificate',
        pd and 27 < 32,
    )
    checks.check(
        '37 actual separated deep-run pairs retain their exact defect',
        pairs and count == 37,
    )
    checks.check(
        'every weighted core charge exceeds one and retains both charge bounds', charge
    )
    checks.check(
        'all 37 pairs are already primitive, so gcd normalization removes no core',
        primitive,
    )
    checks.check(
        'all 221 possible selected pairs retain exact primitive normalization',
        all_pairs and all_count == 221,
    )
    checks.check(
        'no splice among the 221 finite pd pairs has weighted charge at most one',
        all_charges,
    )
    # Exact rational checks of the scalar rate comparison supplement its
    # all-i proof by completing the square; they are not orbit witnesses.
    checks.check(
        'scalar summability comparison at fixed rational epsilon values',
        all(
            epsilon * i * i - i >= -1 / (4 * epsilon)
            for epsilon in (Fraction(1, 2), Fraction(1, 10), Fraction(1, 100))
            for i in range(1, 1001)
        ),
    )


def check_core_controls(checks: Checker, cases: dict) -> None:
    """Use every commissioned old-event control, without a new lift claim."""
    seeds = []
    for copies in range(2, 9):
        for lift in range(1, 13):
            seed, remainder = divmod(23 + (1 << (5 * copies)) * lift, 5)
            if not remainder:
                seeds.append(seed)
    for case in cases['signed_parents']:
        seeds.append((1568693 + (1 << (19 * case['r'])) * case['lift']) // -7153)
    word = mechanical(1054, 665)
    delta, modulus = (1 << 1054) - 3**665, 1 << (3 * 1054)
    seeds.append(carry(word) * pow(delta, -1, modulus) % modulus + modulus)
    valid, pairs = True, 0
    for seed in seeds:
        values = orbit(seed, 48)
        starts = run_starts(values)
        current = 0
        for left, right in pairwise(starts):
            data = run_bridge(values, left, right)
            valid &= primitive_identity(data)
            valid &= (
                Fraction(1, 3 ** depth(values[left]) * data.core_left + 1)
                <= data.charge
            )
            current += 1
        valid &= current > 0
        pairs += current
    checks.check(
        'primitive run bridges on all 17 positive, six signed and L886 controls',
        valid and len(seeds) == 24 and pairs > 0,
        f'{pairs} actual pairs in the first 48 steps of each old-event start',
    )


def check_splicing(checks: Checker) -> None:
    """Test literal three-run composition and the nonmonotone weighted cost."""
    deposits = charges = cofactors = normalization = True
    count = 0
    recurrence = rising_height = True
    for seed in range(1, 257):
        values = to_one(seed, 2000)
        starts = run_starts(values)
        for left, right in pairwise(starts):
            data = run_bridge(values, left, right)
            recurrence &= data.weight == 0
            recurrence &= data.deposit == (1 << data.length) - 1
            recurrence &= data.minimum == 2 * values[right]
            recurrence &= (
                data.height == 3 ** depth(values[left]) * data.core_left + data.deposit
            )
            if values[right] >= values[left]:
                rising_height &= data.height <= data.minimum**3
        for left, middle, right in zip(starts, starts[1:], starts[2:]):
            first, second = (
                run_bridge(values, left, middle),
                run_bridge(values, middle, right),
            )
            outer = run_bridge(values, left, right)
            d = depth(values[middle])
            deposits &= (
                outer.deposit
                == 3 ** (d + second.weight) * first.deposit
                + (1 << (first.length + d)) * second.deposit
            )
            charges &= (
                outer.charge
                == first.charge + second.charge - first.charge * second.charge
            )
            charges &= outer.charge >= max(first.charge, second.charge)
            cofactors &= outer.cofactor <= first.cofactor * second.cofactor
            normalization &= all(
                primitive_identity(data) for data in (first, second, outer)
            )
            count += 1
    checks.check(
        'literal deposits compose over every consecutive run triple for seeds 1 through 256',
        deposits and count > 0,
        f'{count} triples',
    )
    checks.check('spliced raw charge increases by the exact product identity', charges)
    checks.check(
        'primitive rough-core products obey the multiplicative triangle bound',
        cofactors and normalization,
    )
    checks.check(
        'all consecutive run pairs retain the autonomous actual recurrence', recurrence
    )
    checks.check(
        'every nondecreasing adjacent run pair has polynomial bridge height',
        rising_height,
    )
    values = to_one(41, 2000)
    first, second, outer = (
        run_bridge(values, a, b) for a, b in ((0, 10), (10, 25), (0, 25))
    )
    costs = tuple(data.cofactor * data.charge for data in (first, second, outer))
    checks.check(
        'seed 41 supplies the retained genuine pd-compatible nonlocal core return',
        tuple(values[t] for t in (0, 10, 25)) == (41, 91, 167)
        and tuple(depth(values[t]) for t in (0, 10, 25)) == (1, 2, 3)
        and all(depth(values[t]) == 3 and full_pd_at_one(values, t) for t in (4, 13))
        and tuple(data.cofactor for data in (first, second, outer)) == (161, 161, 1)
        and (outer.height // outer.common, outer.minimum) == (134217728, 31)
        and costs
        == (Fraction(8239, 2048), Fraction(138989, 65536), Fraction(5077565, 134217728))
        and costs[2] < min(costs[:2]),
    )


def check_inverse_height_family(checks: Checker) -> None:
    """Seven exact members supplement, rather than prove, the infinite family."""
    word = (1, 1, 0, 1, 0, 0, 1, 1, 1, 0)
    actual = pd = formulas = True
    for k in range(7):
        exponent = 28 + 2916 * k
        seed, remainder = divmod(499 * (1 << exponent) - 1837, 729)
        values = orbit(seed, 10)
        actual &= remainder == 0 and seed > 0 and carry(word) == 1837
        actual &= tuple(x % 2 for x in values[:-1]) == word
        actual &= values[-1] == 499 * (1 << (exponent - 10))
        depths = [depth(x) for x in values]
        pd &= depths[3] == 1
        pd &= all(3 * depths[t] - 2 * t <= -3 for t in range(3, 11))
        # Every padded point is even; the universal (x+1)^3 bound at
        # endpoint 499 puts the whole later tail below the time-10 score.
        pd &= 1 << (2 * (exponent - 10)) > 500**3 and 27 < 32
        data = run_bridge(values, 0, 6)
        m = data.core_left
        height = data.height // data.common
        formulas &= primitive_identity(data) and data.common == 3
        formulas &= (data.length, data.weight, data.deposit) == (4, 1, 15)
        formulas &= rough_core(m) == m and data.core_right % 9 == 3
        formulas &= height == 9 * m + 5
        formulas &= data.cofactor == m * height // 128
        formulas &= data.charge == Fraction(5, height)
        formulas &= data.cofactor * data.charge == Fraction(5 * m, 128) > 1
        formulas &= data.minimum == (27 * m - 1) // 8
        formulas &= height <= 3 * data.minimum and data.minimum <= height
        rise = run_bridge(values, 0, 3)
        formulas &= values[3] >= values[0] and primitive_identity(rise)
        formulas &= (rise.common, rise.height, rise.minimum) == (
            1,
            9 * m + 1,
            9 * m - 1,
        )
        formulas &= rise.cofactor == m * (9 * m + 1) // 4
        formulas &= rise.cofactor * rise.charge == Fraction(m, 4)
    checks.check(
        'seven literal padded inverse-height family members with one endpoint', actual
    )
    checks.check('each depth-one checkpoint has a whole-future pd certificate', pd)
    checks.check(
        'inverse-height charge, comparable minimum and growing primitive cost are exact',
        formulas,
    )
    checks.check(
        'family progression preserves its defining residue data',
        pow(2, 2916, 3**7) == 1 and pow(2, 2916, 5) == 1,
    )
    checks.check(
        'the common endpoint 499 reaches one in exactly 33 steps',
        len(to_one(499, 1000)) - 1 == 33,
    )

    # Arbitrarily deep finite profiles are proved in the text. Here test
    # d=2,...,12 at their base completion and a further eleven paddings.
    actual = pd = True
    count = 0
    for d in range(2, 13):
        zeros = (3 * d + 1) // 2 - 1
        prefix = (1,) * d + (0, 1) + (0,) * zeros + (1,) * (d + 1) + (0,)
        length, ones, cc = len(prefix), sum(prefix), carry(prefix)
        for extra in range(12):
            exponent = length + 3 * ones + extra
            endpoint = cc * pow(2, -exponent, 3**ones) % (3**ones)
            seed, remainder = divmod(endpoint * (1 << exponent) - cc, 3**ones)
            values = orbit(seed, length)
            actual &= remainder == 0 and seed > 0
            actual &= tuple(x % 2 for x in values[:-1]) == prefix
            actual &= values[-1] == endpoint * (1 << (exponent - length))
            point, next_run = d + 1, d + zeros + 2
            pd &= depth(values[point]) == 1 and depth(values[next_run]) == d + 1
            pd &= all(
                3 * depth(values[t]) - 2 * t <= 3 - 2 * point
                for t in range(point, length + 1)
            )
            pd &= (endpoint + 1) ** 3 < 1 << (2 * (exponent - length))
            count += 1
    checks.check(
        '132 deeper positive profiles preserve their prescribed branches',
        actual and count == 132,
    )
    checks.check('all 132 have depth-one pd against the entire actual future', pd)


def main() -> int:
    """Run the declared finite domains with exit-determining checks."""
    evidence_parser(__doc__).parse_args()
    cases = json.loads(
        (Path(__file__).parent / 'assets' / 'control_cases.json').read_text()
    )
    checks = Checker()
    check_cylinders(checks)
    check_returns(checks, cases)
    check_signed(checks, cases)
    check_halo_range(checks)
    check_normalized_bridges(checks, cases)
    check_products(checks)
    check_deep_cores(checks, cases)
    check_core_controls(checks, cases)
    check_splicing(checks)
    check_inverse_height_family(checks)
    nonlocal_probe = runpy.run_path(
        str(Path(__file__).parent / 'nonlocal_returns' / 'main.py')
    )
    nonlocal_probe['run_checks'](checks)
    count_probe = runpy.run_path(
        str(Path(__file__).parent / 'count_returns' / 'main.py')
    )
    count_probe['run_checks'](checks)
    drift_probe = runpy.run_path(
        str(Path(__file__).parent / 'drift_records' / 'main.py')
    )
    drift_probe['run_checks'](checks)
    translated_probe = runpy.run_path(
        str(Path(__file__).parent / 'translated_returns' / 'main.py')
    )
    translated_probe['run_checks'](checks)
    discovery_probe = runpy.run_path(
        str(Path(__file__).parent / 'discovery_comparison' / 'main.py')
    )
    discovery_probe['run_checks'](checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
