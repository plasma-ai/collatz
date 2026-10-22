"""Exact finite controls for the compact phase and its scalar relaxation.

Default coverage: all positive conductor cells through length eight, all
suffix weights, three fixed radii and the adaptive radius. No scan is a
uniform phase theorem. Rational logarithm certificates check the infinite
counterfamily's fixed constants without constructing its enormous words.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb


def carry(word: tuple[int, ...]) -> int:
    """Compose branches; the independent direct evaluator below uses rationals."""
    value = 0
    for position, bit in enumerate(word):
        value = 3**bit * value + bit * 2**position
    return value


def forward(value: Fraction, word: tuple[int, ...]) -> Fraction:
    """Evaluate formal branches, without replacing them by integer parity."""
    for bit in word:
        value = (3 * value + 1) / 2 if bit else value / 2
    return value


def actual(value: int, length: int) -> tuple[int, tuple[int, ...]]:
    """Evaluate the actual positive or negative integer itinerary."""
    word = []
    for _ in range(length):
        bit = value % 2
        word.append(bit)
        value = (3 * value + 1) // 2 if bit else value // 2
    return value, tuple(word)


def tent(distance: Fraction, radius: Fraction) -> Fraction:
    """The normalized compact tent, with boundary value zero."""
    return max(Fraction(0), 1 - abs(distance) / radius)


def adaptive_radius(length: int, weight: int, level: int) -> Fraction:
    """Round 8*A*lambda^(m/K) upward to a dyadic radius, capped at one."""
    left = (8 * length)**weight * 3**(weight * level)
    right = 2**(length * level)
    if left >= right:
        return Fraction(1)
    exponent = 0
    while left * 2**((exponent + 1) * weight) <= right:
        exponent += 1
    return Fraction(1, 2**exponent)


def distance_to_lattice(value: Fraction, residue: int, modulus: int) -> Fraction:
    """Check both translates adjacent to the exact real value."""
    quotient = (value - residue) / modulus
    lower = quotient.numerator // quotient.denominator
    return min(abs(value - residue - modulus * lower),
               abs(value - residue - modulus * (lower + 1)))


def finite_compact_checks() -> dict[str, bool]:
    """Compare direct phase values with a separate suffix/prefix construction."""
    laws: dict[tuple[int, int], list[tuple[int, ...]]] = {}
    for length in range(9):
        for weight in range(length + 1):
            laws[length, weight] = []
        for word in product((0, 1), repeat=length):
            laws[length, sum(word)].append(word)

    exact = weights = predecessors = cutoff = relaxed = envelope = True
    radius_control = scale_control = True
    missed_shift = cut_matters = fake_detected = False
    for length in range(2, 9):
        for weight in range(1, length + 1):
            conductor = 2**length - 3**weight
            if conductor <= 0:
                continue
            count = comb(length, weight)
            delta = Fraction(conductor, 2**length)
            words = laws[length, weight]
            for level in range(1, weight + 1):
                modulus = 3**level
                adaptive = adaptive_radius(length, weight, level)
                target_power = Fraction((8 * length)**weight * 3**(weight * level),
                                        2**(length * level))
                radius_control &= (adaptive == 1 if target_power >= 1 else
                                   target_power <= adaptive**weight < 2**weight * target_power)
                if weight >= 2 and level * level <= weight and 2**length >= 2 * 3**weight:
                    scale_control &= (Fraction(conductor) * adaptive / modulus)**2 >= 2**(length - 2)
                cut_counts: Counter[int] = Counter()
                for word in words:
                    cut = [i for i, bit in enumerate(word) if bit][-level]
                    cut_counts[length - cut] += 1
                weights &= sum(cut_counts.values()) == count
                weights &= all(
                    multiplicity == comb(length - b, weight - level) * comb(b - 1, level - 1)
                    for b, multiplicity in cut_counts.items()
                )

                for radius in {Fraction(1), Fraction(1, 2), Fraction(1, 8), adaptive}:
                    direct = unrestricted = joint = wrong_shift = Fraction(0)
                    scalar = scalar_envelope = Fraction(0)
                    for word in words:
                        value = Fraction(carry(word), conductor)
                        residue = carry(word) * pow(conductor, -1, modulus) % modulus
                        contribution = modulus * tent(distance_to_lattice(value, residue, modulus), radius)
                        unrestricted += contribution
                        if value <= length:
                            direct += contribution

                    for b in cut_counts:
                        a, k = length - b, weight - level
                        slope = Fraction(modulus, 2**b)
                        width = delta * radius / slope
                        prefixes = laws[a, k]
                        suffixes = [v for v in laws[b, level] if v[0]]
                        scalar_envelope += (len(prefixes) * modulus * (1 + width)
                                            * sum(slope <= y for y in range(1, length + 1)))
                        for prefix in prefixes:
                            prefix_offset = forward(Fraction(0), prefix)
                            prefix_slope = Fraction(3**k, 2**a)
                            for suffix in suffixes:
                                suffix_offset = forward(Fraction(0), suffix)
                                residue = carry(suffix) * pow(2**b, -1, modulus) % modulus
                                value = (slope * prefix_offset + suffix_offset) / delta
                                for y in range(1, length + 2):
                                    if y % modulus != residue:
                                        continue
                                    z = Fraction(2**b * y - carry(suffix), modulus)
                                    predecessors &= (z.denominator == 1 and z > 0
                                                     and z.numerator % 2 == 1
                                                     and actual(z.numerator, b) == (y, suffix))
                                    error = forward(Fraction(y), prefix) - z
                                    exact &= value - y == slope * error / delta
                                    allowed = prefix_offset <= (delta * length - suffix_offset) / slope
                                    mass = tent(error, width)
                                    if mass and allowed:
                                        cutoff &= y <= length
                                    if 1 <= y < length and mass:
                                        cutoff &= allowed
                                    if y == length:
                                        cutoff &= allowed == (error <= 0)
                                    if allowed:
                                        joint += modulus * mass
                                        wrong_shift += modulus * tent(prefix_offset - z, width)

                            for y in range(1, length + 1):
                                if y % 3 == 0:
                                    continue
                                center = prefix_slope * y + prefix_offset
                                upper = min(center + width, Fraction(y) / slope)
                                lower = max(Fraction(1), center - width)
                                z_start = max(1, lower.numerator // lower.denominator)
                                if z_start % 2 == 0:
                                    z_start += 1
                                for z in range(z_start, upper.numerator // upper.denominator + 1, 2):
                                    fake_offset = y - slope * z
                                    fake_value = (slope * prefix_offset + fake_offset) / delta
                                    if 0 < fake_value <= length:
                                        scalar += modulus * tent(center - z, width)
                                        if y == z == 1 and tent(center - z, width) and b != 2 * level:
                                            fake_detected |= actual(1, b)[0] != 1 or sum(actual(1, b)[1]) != level
                    exact &= direct == joint
                    relaxed &= direct <= scalar
                    envelope &= scalar <= scalar_envelope
                    missed_shift |= joint != wrong_shift
                    cut_matters |= direct != unrestricted

    return {
        'compact cut equals the direct actual phase in every tested positive cell': bool(exact),
        'compact cut keeps every original fiber weight including singleton fibers': bool(weights),
        'selected compact endpoints have actual positive odd suffix predecessors': bool(predecessors),
        'compact support pays the endpoint and real-cut boundary cases': bool(cutoff),
        'scalar odd-lattice relaxation dominates but changes the literal suffix set': bool(relaxed and fake_detected),
        'finite odd-lattice envelope bounds the composed scalar sum': bool(envelope),
        'adaptive dyadic radius and coarse lattice scale hold exactly': bool(radius_control and scale_control),
        'mutation controls detect the lost prefix shift and the lost real cut': bool(missed_shift and cut_matters),
    }


def logarithm_bounds(value: Fraction, terms: int = 96) -> tuple[Fraction, Fraction]:
    """Rational atanh series and its absolute geometric remainder."""
    z = (value - 1) / (value + 1)
    partial = sum((2 * z**(2 * j + 1) / (2 * j + 1) for j in range(terms)), Fraction(0))
    tail = 2 * abs(z)**(2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return (partial, partial + tail) if z >= 0 else (partial - tail, partial)


def compact_constant_checks() -> dict[str, bool]:
    """Check the exact fixed-density family and independent finite fixtures."""
    l2, u2 = logarithm_bounds(Fraction(2))
    l3, u3 = logarithm_bounds(Fraction(3))
    a0, k0 = 1000000, 630929
    p0 = Fraction(k0, a0)
    p_valid = u2 / (l3 + Fraction(1, 600000)) < p0 < l2 / u3
    half_slope = a0 * l2 - k0 * u3 > u2
    polynomial = 8 * a0**2 * 64**2 < 2**64
    # Monotonicity of t^2 / 2^t for all integer t>=3 follows from (t+1)^2<2t^2.
    polynomial &= 4**2 < 2 * 3**2
    probability = rotation = True
    for b in range(2, 11):
        for m in range(1, b):
            r = b
            a, k = r * b, r * m
            ratio = Fraction(comb(a - b, k - m), comb(a, k))
            probability &= ratio >= Fraction(1, 4) * Fraction(m, b)**m * Fraction(b - m, b)**(b - m)
            if 2**b < 2 * 3**m:
                continue
            for word in product((0, 1), repeat=b):
                if sum(word) != m:
                    continue
                # A purely rational weaker bound for the rotation argument.
                candidates = [word[j:] + word[:j] for j in range(b)]
                rotation &= min(Fraction(carry(v), 2**b - 3**m) for v in candidates) < b

    word = (1, 1, 1, 0, 0, 0, 1, 0)
    value = Fraction(carry(word), 2**8 - 3**4)
    residue = carry(word) * pow(2**8 - 3**4, -1, 9) % 9
    nonclosure = (carry(word) == 121 and residue == 1
                  and value == Fraction(121, 175)
                  and 9 * tent(value - 1, Fraction(1)) == Fraction(1089, 175)
                  and carry(word) % (2**8 - 3**4) != 0)
    closures = all(actual(1, 2 * m) == (1, (1, 0) * m) for m in range(1, 13))
    negative = actual(-17, 11)
    controls = (closures and negative[0] == -17 and sum(negative[1]) == 7
                and 2**11 - 3**7 == -139)
    # The radius becomes uncapped on a small-density control; the large
    # near-critical family is certified by inequalities, not materialized.
    dyadic = adaptive_radius(256, 128, 64)
    power = Fraction((8 * 256)**128 * 3**(128 * 64), 2**(256 * 64))
    dyadic_check = power < 1 and power <= dyadic**128 < 2**128 * power
    return {
        'fixed rational density lies strictly between the fence and the critical density': bool(p_valid),
        'fixed base slope is below one half and the family is uncapped for t>=64': bool(half_slope and polynomial),
        'original suffix probability lower bound passes its exact finite controls': bool(probability),
        'contracting rotation selectors pass exact finite controls': bool(rotation),
        'compact phase has a positive nonclosure witness': bool(nonclosure),
        'trivial closures and the signed negative control remain distinguished': bool(controls),
        'adaptive radius has a checked uncapped rational control': bool(dyadic_check),
    }


def compact_phase_checks() -> dict[str, bool]:
    """Run all finite identities, mutation controls and exact constants."""
    return finite_compact_checks() | compact_constant_checks()


@cache
def inverse_paths(root: int, steps: int, budget: int) -> tuple[tuple[int, ...], ...]:
    """Enumerate inverse exponent sequences, starting at the terminal odd root."""
    if steps == 0:
        return ((),)
    paths = []
    for exponent in range(1, budget - steps + 2):
        numerator = 2**exponent * root - 1
        if numerator % 3 == 0:
            predecessor = numerator // 3
            for rest in inverse_paths(predecessor, steps - 1, budget - exponent):
                paths.append((exponent, *rest))
    return tuple(paths)


def inverse_transfer_checks() -> dict[str, bool]:
    """Compare fixed-count endpoint slices with independent inverse paths."""
    laws = {
        (length, weight): [word for word in product((0, 1), repeat=length)
                          if sum(word) == weight]
        for length in range(9) for weight in range(length + 1)
    }
    dictionary = tilted = binomial = endpoint = positive = density = True
    even_mutation = False
    for length in range(2, 9):
        for weight in range(length // 2 + 1, length + 1):
            conductor = 2**length - 3**weight
            if conductor <= 0:
                continue
            count = comb(length, weight)
            p = Fraction(weight, length)
            complement = 1 - p
            for level in range(1, weight + 1):
                modulus = 3**level
                max_suffix = length - weight + level
                for y in range(1, length + 1):
                    root, even_steps = y, 0
                    while root % 2 == 0:
                        root //= 2
                        even_steps += 1
                    literal_paths = set()
                    actual_weight = binomial_weight = Fraction(0)
                    for suffix_length in range(level, max_suffix + 1):
                        coefficient = Fraction(comb(length - suffix_length, weight - level), count)
                        tilt = p**level * complement**(suffix_length - level)
                        binomial &= coefficient <= (length + 1) * tilt
                        for suffix in laws[suffix_length, level]:
                            if not suffix[0]:
                                continue
                            numerator = 2**suffix_length * y - carry(suffix)
                            if numerator <= 0 or numerator % modulus:
                                continue
                            predecessor = numerator // modulus
                            literal_paths.add((suffix_length, predecessor, suffix))
                            actual_weight += modulus * tilt
                            binomial_weight += modulus * coefficient

                    completed_paths = set()
                    inverse_weight = Fraction(0)
                    for exponents in inverse_paths(root, level, max_suffix + even_steps):
                        # First inverse exponent is last in forward order.
                        if exponents[0] <= even_steps:
                            continue
                        total = sum(exponents)
                        predecessor = root
                        for exponent in exponents:
                            predecessor = (2**exponent * predecessor - 1) // 3
                        word = tuple(bit for exponent in reversed(exponents)
                                     for bit in (1, *(0,) * (exponent - 1)))
                        positive &= predecessor > 0 and predecessor % 2 == 1
                        positive &= 2**total * root >= modulus
                        positive &= actual(predecessor, total) == (root, word)
                        suffix = word[:total - even_steps]
                        completed_paths.add((total - even_steps, predecessor, suffix))
                        path_weight = (3 * p)**level * complement**(total - level)
                        inverse_weight += path_weight
                        p_star = Fraction(3, 5)
                        p_larger = Fraction(5, 8)
                        old_weight = (3 * p_star)**level * (1 - p_star)**(total - level)
                        new_weight = (3 * p_larger)**level * (1 - p_larger)**(total - level)
                        density &= (new_weight / old_weight == (p_larger / p_star)**level
                                    * ((1 - p_larger) / (1 - p_star))**(total - level))
                    dictionary &= literal_paths == completed_paths
                    tilted &= actual_weight == complement**(-even_steps) * inverse_weight
                    even_mutation |= bool(even_steps and actual_weight != inverse_weight)

                    for radius in (Fraction(1), Fraction(1, 2), Fraction(1, 8)):
                        direct = Fraction(0)
                        for word in laws[length, weight]:
                            numerator = carry(word)
                            value = Fraction(numerator, conductor)
                            residue = numerator * pow(conductor, -1, modulus) % modulus
                            if y % modulus == residue and value <= length:
                                direct += modulus * tent(value - y, radius) / count
                        endpoint &= direct <= binomial_weight <= (length + 1) * actual_weight
    return {
        'literal suffixes equal independently enumerated completed inverse paths': bool(dictionary),
        'completed inverse paths have positive odd starts and the stated length bound': bool(positive),
        'original fixed-count coefficients obey the binomial mode bound': bool(binomial),
        'geometric inverse weights retain the exact even-endpoint completion factor': bool(tilted),
        'direct compact endpoint slices satisfy the truncated inverse upper bound': bool(endpoint),
        'mutation control detects omission of the even-endpoint factor': bool(even_mutation),
        'density weight ratios agree on the unchanged literal path set': bool(density),
    }
