"""Exact finite evaluators for companion paths and relative states."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache

from gmpy2 import bit_scan1, mpz


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(value):
    """One literal full S letter, also valid for negative integers."""
    if value & 1:
        return 'o', (3 * value + 1) // 2, 1, 1
    if value & 2:
        return 'p', (value - 2) // 4, 0, 2
    return 'u', 3 * (value // 4), 1, 2


def replay(value, word):
    for wanted in word:
        actual, value, _, _ = step(value)
        require(actual == wanted, f'literal guard: expected {wanted}, got {actual}')
    return value


def shadow(word):
    numerator = ternary = binary = 0
    for char in word:
        if char == 'o':
            numerator *= 3
            ternary += 1
            binary += 1
        else:
            require(char in 'up', 'forward alphabet')
            numerator = (3 * numerator if char == 'u' else numerator) + (1 << binary)
            ternary += char == 'u'
            binary += 2
    return numerator, ternary, binary


@lru_cache(maxsize=200000)
def representation_mask(numerator, binary):
    """All ternary counts of up-start words with the stated exact C,b."""
    if numerator == 0:
        return int(binary == 0)
    if binary < 2 or numerator < 0 or numerator > 3 ** (binary - 2):
        return 0
    result = 0
    if numerator % 3 == 0:
        result |= representation_mask(numerator // 3, binary - 1) << 1
    previous = numerator - (1 << (binary - 2))
    if previous >= 0:
        result |= representation_mask(previous, binary - 2)
        if previous % 3 == 0:
            result |= representation_mask(previous // 3, binary - 2) << 1
    return result


def microletter(phase, bit):
    """Return ternary increment, affine offset, next phase."""
    if phase == 0:
        return (1, 1, 0) if bit else (0, 0, 1)
    return (0, -1, 0) if bit else (1, 0, 0)


def relative_step(state, bit):
    exponent, numerator, phase, companion_phase = state
    a, offset, next_phase = microletter(phase, bit)
    aa, other_offset, next_companion = microletter(
        companion_phase, (bit + numerator) & 1
    )
    next_exponent = exponent + aa - a
    power = aa + max(-next_exponent, 0) - max(-exponent, 0)
    require(power in (0, 1), 'relative numerator exponent')
    next_numerator = (
        3**power * numerator
        + other_offset * 3 ** max(-next_exponent, 0)
        - offset * 3 ** max(next_exponent, 0)
    )
    require(next_numerator % 2 == 0, 'relative numerator integrality')
    return next_exponent, next_numerator // 2, next_phase, next_companion


def inactive_count(state, length):
    """Number of bit words with no active step, via exact killed-tree counts."""
    states = Counter({state: 1})
    for _ in range(length):
        following = Counter()
        for current, count in states.items():
            k, numerator, phase, other_phase = current
            if (numerator + phase + other_phase) & 1:
                continue
            for bit in (0, 1):
                successor = relative_step(current, bit)
                require(successor[0] == k, 'inactive exponent')
                following[successor] += count
        states = following
    return sum(states.values())


def exponent_valuation(exponent):
    require(exponent != 0, 'nonzero exponent for pause valuation')
    value = abs(exponent)
    return 1 if value & 1 else 2 + ((value & -value).bit_length() - 1)


PHASE_01 = (
    (1, 2, 1, 1, 1, -1),
    (0, 8, 1, 3, 1, 0),
    (2, 8, 5, 3, 2, -2),
    (4, 8, 4, 3, 2, -4),
    (6, 8, 6, 3, 1, -2),
)
PHASE_11 = (
    (0, 2, 1, 1, 0, 0),
    (1, 8, 7, 3, 2, -1),
    (3, 8, 1, 3, 1, -1),
    (5, 8, 4, 3, 1, 1),
    (7, 8, 0, 3, 2, 1),
)


def check_phase_rule(phase, other_phase, numerator):
    swap = (phase, other_phase) == (1, 0)
    translation = -numerator if swap else numerator
    rules = PHASE_11 if phase == other_phase else PHASE_01
    matching = [row for row in rules if translation % row[1] == row[0]]
    require(len(matching) == 1, 'unique phase cylinder')
    _, _, value, binary, ternary, constant = matching[0]
    value = value - numerator if swap else value
    companion = value + numerator
    a = aa = 0
    for _ in range(binary):
        da, offset, phase = microletter(phase, value & 1)
        daa, other_offset, other_phase = microletter(other_phase, companion & 1)
        value = (3**da * value + offset) // 2
        companion = (3**daa * companion + other_offset) // 2
        a += da
        aa += daa
    require(phase == other_phase == 0 and a == aa == ternary, 'phase rule counts')
    expected = Fraction(3**ternary * translation + constant, 1 << binary)
    require(expected.denominator == 1, 'phase rule integral endpoint')
    require(
        companion - value == (-expected if swap else expected), 'phase rule endpoint'
    )


def advance(value, target=None, cap=50000000):
    """Exact maximal-run batching; reject an unfinished capped trajectory."""
    require(value >= 0 and (target is None or target >= 0), 'ordinary input')
    value = mpz(value)
    ternary = binary = letters = 0
    while value and (target is None or binary < target):
        if value & 1:
            run = int(bit_scan1(value + 1))
            if target is not None:
                run = min(run, target - binary)
            value = mpz(3) ** run * ((value + 1) >> run) - 1
            ternary += run
            binary += run
        elif value & 2:
            shifted = 3 * value + 2
            run = int(bit_scan1(shifted)) // 2
            if target is not None:
                run = min(run, (target - binary + 1) // 2)
            value = ((shifted >> (2 * run)) - 2) // 3
            binary += 2 * run
        else:
            run = int(bit_scan1(value)) // 2
            if target is not None:
                run = min(run, (target - binary + 1) // 2)
            value = mpz(3) ** run * (value >> (2 * run))
            ternary += run
            binary += 2 * run
        require(run >= 1, 'positive batched run')
        letters += run
        require(binary <= cap, 'trajectory unfinished at binary safety cap')
    return value, ternary, binary, letters


def simple(value, target=None, cap=50000000):
    ternary = binary = letters = 0
    while value and (target is None or binary < target):
        _, value, da, db = step(value)
        ternary += da
        binary += db
        letters += 1
        require(binary <= cap, 'single-letter safety cap')
    return value, ternary, binary, letters


def rational_completion(value):
    ternary = binary = 0
    seen = set()
    while value:
        require(value not in seen and len(seen) < 10000, 'uncompleted rational control')
        seen.add(value)
        residue = value.numerator * pow(value.denominator, -1, 4) % 4
        if residue & 1:
            value = (3 * value + 1) / 2
            ternary += 1
            binary += 1
        elif residue == 0:
            value = 3 * value / 4
            ternary += 1
            binary += 2
        else:
            value = (value - 2) / 4
            binary += 2
    return ternary, binary


class CompletedClocks:
    """Memoize only trajectories whose continuation has reached zero."""

    def __init__(self):
        self.cache = {0: (0, 0)}

    def counts(self, value):
        original = value
        trail = []
        seen = set()
        while value not in self.cache:
            require(value >= 0 and value not in seen, 'uncompleted ordinary control')
            require(len(trail) < 100000, 'completion safety cap')
            seen.add(value)
            _, successor, da, db = step(value)
            trail.append((value, da, db))
            value = successor
        ternary, binary = self.cache[value]
        for value, da, db in reversed(trail):
            ternary += da
            binary += db
            self.cache[value] = ternary, binary
        return self.cache[original]

    def invariant(self, value):
        ternary, binary = self.counts(value)
        return binary - 2 * ternary

    def minus_one(self, value, owner):
        length = ((value + 1) & -(value + 1)).bit_length() - 1
        return [
            (excess, ((value + 1) >> excess) - 1)
            for excess in range(1, length + 1)
            if ((value + 1) >> excess) - 1 < owner
            and self.invariant(value) - self.invariant(((value + 1) >> excess) - 1)
            == excess
        ]

    def minus_three(self, value, owner):
        part = value + 3
        binary = (part & -part).bit_length() - 1
        part >>= binary
        ternary = 0
        while part % 3 == 0:
            part //= 3
            ternary += 1
        found = []
        candidates = []
        power_three = part
        exponent_three = 0
        while power_three < owner + 3:
            shifted = power_three
            exponent_two = 0
            while shifted < owner + 3:
                if shifted >= 3:
                    donor = shifted - 3
                    candidates.append(donor)
                    if self.invariant(value) - self.invariant(donor) == (
                        binary + 2 * ternary - exponent_two - 2 * exponent_three
                    ):
                        found.append(donor)
                shifted *= 2
                exponent_two += 1
            power_three *= 3
            exponent_three += 1
        return found, sorted(candidates)


DONORS = (
    (1, 0, 'P', 0, 2, 1, Fraction(2, 3), 1),
    (2, 0, 'UPV', 2, 5, 0, Fraction(1, 3), 4),
    (3, 0, 'PU', 1, 4, 0, Fraction(1, 4), 3),
    (4, 0, 'UVP', 2, 5, 0, Fraction(1, 12), 1),
    (6, 0, 'PVUU', 3, 7, -1, Fraction(1, 32), 3),
    (7, 0, 'PUVVVPV', 5, 10, -2, Fraction(1, 64), 12),
    (9, 1, 'PPUVVUVV', 6, 12, -2, Fraction(1, 128), 6),
    (10, 0, 'UVVUPUVV', 7, 12, -3, Fraction(1, 1024), 6),
)
