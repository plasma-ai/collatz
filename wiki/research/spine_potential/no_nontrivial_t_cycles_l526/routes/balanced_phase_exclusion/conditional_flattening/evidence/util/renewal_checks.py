"""Exact finite checks of fixed-sum laws and the length-generating operator.

Domains and limitations are documented by the owning evidence page. This
helper uses integers and Gaussian rationals, writes no files, and does not
replace the all-modulus analytic proof with a finite spectral calculation.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

from tools import Checker

Gaussian = tuple[Fraction, Fraction]


def add(x: Gaussian, y: Gaussian) -> Gaussian:
    return x[0] + y[0], x[1] + y[1]


def subtract(x: Gaussian, y: Gaussian) -> Gaussian:
    return x[0] - y[0], x[1] - y[1]


def multiply(x: Gaussian, y: Gaussian) -> Gaussian:
    return x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0]


def scale(c: Fraction, x: Gaussian) -> Gaussian:
    return c * x[0], c * x[1]


def turn(x: Gaussian, phase: int) -> Gaussian:
    """Multiply by i**phase without floating-point arithmetic."""
    return ((x[0], x[1]), (-x[1], x[0]), (-x[0], -x[1]), (x[1], -x[0]))[phase % 4]


def energy(vector: list[Gaussian]) -> Fraction:
    return sum((x * x + y * y for x, y in vector), Fraction())


def difference(left: list[Gaussian], right: list[Gaussian]) -> list[Gaussian]:
    return [subtract(x, y) for x, y in zip(left, right, strict=True)]


def b_operator(vector: list[Gaussian]) -> list[Gaussian]:
    modulus = len(vector)
    inverse = pow(2, -1, modulus)
    return [vector[x * inverse % modulus] for x in range(modulus)]


def c_operator(vector: list[Gaussian]) -> list[Gaussian]:
    modulus = len(vector)
    return [vector[(3 * x + 1) % modulus] for x in range(modulus)]


def geometric_operator(vector: list[Gaussian], p: Fraction, phase: int) -> list[Gaussian]:
    """Sum p*z*B/(1-(1-p)*z*B) exactly on each B permutation cycle."""
    modulus, inverse, q = len(vector), pow(2, -1, len(vector)), 1 - p
    result = []
    for x in range(modulus):
        orbit = [x]
        after = inverse * x % modulus
        while after != x:
            orbit.append(after)
            after = inverse * after % modulus
        total = (Fraction(), Fraction())
        for e in range(1, len(orbit) + 1):
            term = scale(p * q ** (e - 1), turn(vector[orbit[e % len(orbit)]], phase * e))
            total = add(total, term)
        denominator = subtract((Fraction(1), Fraction()), turn((q ** len(orbit), Fraction()),
                                                              phase * len(orbit)))
        denominator_norm = denominator[0] ** 2 + denominator[1] ** 2
        reciprocal = denominator[0] / denominator_norm, -denominator[1] / denominator_norm
        result.append(multiply(total, reciprocal))
    return result


def operator_checks(checks: Checker) -> None:
    """Check the noncommuting implementation and proof inequalities exactly."""
    resolvent = commutator = loss = poincare = contraction = True
    complex_seen = False
    for modulus in (5, 13, 37, 139):
        vector = [(Fraction((x * x + 2 * x) % 11), Fraction((3 * x + 1) % 7))
                  for x in range(modulus)]
        mean = scale(Fraction(1, modulus), (sum(x for x, _ in vector), sum(y for _, y in vector)))
        vector = [subtract(x, mean) for x in vector]
        original_energy = energy(vector)
        left = c_operator(vector)
        left = b_operator(left)
        inverse3 = pow(3, -1, modulus)
        left = [left[inverse3 * (x - 1) % modulus] for x in range(modulus)]
        left = [left[2 * x % modulus] for x in range(modulus)]
        translated = [vector[(x + pow(2, -1, modulus)) % modulus] for x in range(modulus)]
        commutator &= left == translated
        translation_energy = energy(difference(translated, vector))
        levels = (modulus - 1).bit_length()
        for p in (Fraction(4, 7), Fraction(3, 5), Fraction(5, 8), Fraction(2, 3)):
            for phase in range(4):
                complex_seen |= phase % 2 == 1
                rotated_b = [turn(x, phase) for x in b_operator(vector)]
                derivative = energy(difference(vector, rotated_b))
                rvector = geometric_operator(vector, p, phase)
                resolvent_left = difference(rvector, [scale(1 - p, turn(x, phase))
                                                      for x in b_operator(rvector)])
                resolvent &= resolvent_left == [scale(p, x) for x in rotated_b]
                defect = original_energy - energy(rvector)
                loss &= derivative / 8 <= defect <= 2 * derivative
                loss &= energy(difference(rvector, vector)) * p * p <= derivative
                poincare &= original_energy <= levels * translation_energy + 2 * levels**2 * derivative
                pvector = c_operator(rvector)
                twice = c_operator(geometric_operator(pvector, p, phase))
                contraction &= (energy(twice) * 512 * levels**2
                                <= (512 * levels**2 - 1) * original_energy)
                contraction &= (sum(x for x, _ in twice), sum(y for _, y in twice)) == (0, 0)
    checks.check('renewal resolvent and affine operator commutator over Gaussian rationals',
                 resolvent and commutator and complex_seen)
    checks.check('length-twisted dissipation and dyadic Poincare inequalities on finite inputs',
                 loss and poincare)
    checks.check('two-step mean-zero contraction at four moduli, four tilts and four phases',
                 contraction)
    impulse = [(Fraction(int(x == 3)), Fraction()) for x in range(5)]
    checks.check('mutation: reversing C and B changes the literal offset',
                 c_operator(b_operator(impulse))[0] == (1, 0)
                 and b_operator(c_operator(impulse))[0] == (0, 0))


def literal_carry(word: tuple[int, ...]) -> int:
    return sum(2**i * 3**sum(word[i + 1:]) for i, bit in enumerate(word) if bit)


def binary_words(length: int, weight: int):
    for positions in combinations(range(length), weight):
        chosen = set(positions)
        yield tuple(int(i in chosen) for i in range(length))


def exponents(word: tuple[int, ...]) -> tuple[int, ...]:
    positions = [i for i, bit in enumerate(word) if bit]
    endpoints = positions[1:] + [len(word)]
    return tuple(end - start for start, end in zip(positions, endpoints, strict=True))


def offset_mod(entries: tuple[int, ...], modulus: int) -> int:
    value = 0
    for e in entries:
        value = (3 * value + 1) * pow(2, -e, modulus) % modulus
    return value


def coefficient_count(length: int, weight: int, modulus: int) -> int:
    """Direct coefficient multiplication of K transition series, without words."""
    table = Counter({(0, 0): 1})
    for completed in range(weight):
        after = Counter()
        remaining = weight - completed - 1
        for (used, residue), number in table.items():
            for e in range(1, length - used - remaining + 1):
                target = (3 * residue + 1) * pow(2, -e, modulus) % modulus
                after[used + e, target] += number
        table = after
    return table[length, 0]


def coefficient_checks(checks: Checker) -> None:
    anchoring = offset = coefficients = mixtures = True
    translation = trace = sparsity = True
    repetition_seen = singleton_seen = False
    zero_with_large_norm = changed_modulus_seen = False
    for length in range(2, 13):
        for weight in range(1, length):
            modulus = 2**length - 3**weight
            if modulus <= 1:
                continue
            full = list(binary_words(length, weight))
            rooted = [word for word in full if word[0]]
            closing = [word for word in full if literal_carry(word) % modulus == 0]
            h1 = sum(word[0] for word in closing)
            offset_counts = Counter(offset_mod(exponents(word), modulus) for word in rooted)
            count = len(rooted)
            square_norm = Fraction(sum(n * n for n in offset_counts.values()), count * count)
            centered_norm = square_norm - Fraction(1, modulus)
            sparsity &= centered_norm >= Fraction(1, count) - Fraction(1, modulus)
            trace &= Fraction(modulus * offset_counts[0], count) == Fraction(
                modulus * len(closing), len(full))
            for start in (0, 1, modulus - 1):
                for word in rooted:
                    residue = start
                    for e in exponents(word):
                        residue = (3 * residue + 1) * pow(2, -e, modulus) % modulus
                    translation &= residue == (start + offset_mod(exponents(word), modulus)) % modulus
            changed_modulus_seen |= (3**weight * pow(2, -length, modulus + 6)) % (modulus + 6) != 1
            if (length, weight) == (12, 7):
                zero_with_large_norm = offset_counts[0] == 0 and centered_norm > Fraction(1, 2 * count)
            anchoring &= length * h1 == weight * len(closing)
            anchoring &= len(rooted) == comb(length - 1, weight - 1)
            for word in rooted:
                entries = exponents(word)
                offset &= (len(entries) == weight and sum(entries) == length
                           and all(e >= 1 for e in entries))
                offset &= (2**length * offset_mod(entries, modulus) - literal_carry(word)) % modulus == 0
                if word in closing:
                    repetition_seen |= any(word == word[:d] * (length // d)
                                           for d in range(1, length) if length % d == 0)
            coefficients &= coefficient_count(length, weight, modulus) == h1
            if weight < 2:
                continue
            k = weight // 2
            ell = weight - k
            counts = Counter(sum(exponents(word)[:k]) for word in rooted)
            predicted = {b: comb(b - 1, k - 1) * comb(length - b - 1, ell - 1)
                         for b in range(k, length - ell + 1)}
            mixtures &= counts == predicted and sum(predicted.values()) == len(rooted)
            singleton_seen |= counts[k] > 0 and comb(k - 1, k - 1) == 1
            p = Fraction(weight, length)
            pi = len(rooted) * p**weight * (1 - p)**(length - weight)
            mixtures &= pi >= p / (length + 1)
    checks.check('odd anchoring preserves total closing counts and actual repetitions through 12',
                 anchoring and repetition_seen)
    checks.check('literal offsets match the full conductor and independent transition coefficients',
                 offset and coefficients)
    checks.check('balanced renewal length weights include singleton blocks and exact tilt normalization',
                 mixtures and singleton_seen)
    checks.check('conditioned maps are translations and their trace is the total closing count',
                 translation and trace and changed_modulus_seen)
    checks.check('sparse fixed-sum law forces a large norm even at a zero closing cell',
                 sparsity and zero_with_large_norm)


def conditional_oscillation_checks(checks: Checker) -> None:
    normalization = support_bound = True
    nonzero_seen = False
    for length, weight in ((8, 5), (12, 7), (16, 10)):
        modulus = 3**weight
        words = [word for word in binary_words(length, weight) if word[0]]
        counts = Counter(offset_mod(exponents(word), modulus) for word in words)
        total = len(words)
        for m in (1, weight // 2, weight):
            coarse_modulus, fiber_size = 3**m, 3**(weight - m)
            cosets = Counter()
            for residue, number in counts.items():
                cosets[residue % coarse_modulus] += number
            numerator = sum(abs(counts[residue] * fiber_size - cosets[residue % coarse_modulus])
                            for residue in range(modulus))
            oscillation = Fraction(numerator, total * fiber_size)
            normalization &= sum(cosets.values()) == total and 0 <= oscillation <= 2
            normalization &= (m != weight or oscillation == 0)
            support_bound &= oscillation >= 2 * (1 - Fraction(total, fiber_size))
            if (length, weight, m) == (16, 10, 1):
                nonzero_seen = oscillation > 1
    checks.check('fixed-sum fine-coset oscillation and its support obstruction at exact finite laws',
                 normalization and support_bound and nonzero_seen)


def endpoint_order_check(checks: Checker, witness: dict) -> None:
    a, k = witness['a'], witness['k']
    xbase, ybase = 2**a, 3**k
    denominator = xbase - ybase
    lower = (ybase - 2**k + denominator - 1) // denominator
    upper = 2**(a - k) * (ybase - 2**k) // denominator
    trajectories = []
    for start in witness['starts']:
        value, bits = start, []
        for _ in range(a):
            bit = value % 2
            bits.append(bit)
            value = (3 * value + 1) // 2 if bit else value // 2
        trajectories.append((value, ''.join(map(str, bits)), literal_carry(tuple(bits))))
    checks.check('actual deep-strip endpoint-order inversion within the necessary interval',
                 7 * k > 4 * a and xbase*xbase-ybase*ybase >= 2**(2*a-1)
                 and [lower, upper] == witness['interval']
                 and [row[0] for row in trajectories] == witness['ends']
                 and [row[1] for row in trajectories] == witness['words']
                 and [row[2] for row in trajectories] == witness['carries']
                 and all(word.count('1') == k for _, word, _ in trajectories)
                 and all(lower <= n <= upper for n in witness['starts'] + witness['ends'])
                 and witness['starts'][0] < witness['starts'][1]
                 and witness['ends'][0] > witness['ends'][1])


def renewal_checks(checks: Checker, witness: dict) -> None:
    coefficient_checks(checks)
    conditional_oscillation_checks(checks)
    operator_checks(checks)
    endpoint_order_check(checks, witness)
