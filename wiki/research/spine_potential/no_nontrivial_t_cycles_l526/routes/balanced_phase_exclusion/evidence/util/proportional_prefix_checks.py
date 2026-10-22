"""Exact controls for proportional prefixes and literal first entrances.

Small cells check the complete length sum, not just a selected cut.
Large trivial-return controls check the uncapped geometry without a word
census. Fractional moments use rational root enclosures. None of these
checks proves the open bound on the possible endpoint-return component.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, isqrt

from .compact_phase_checks import carry, forward, tent


@cache
def words(length: int, weight: int) -> tuple[tuple[int, ...], ...]:
    """Finite formal words; impossible weights have empty support."""
    return tuple(w for w in product((0, 1), repeat=length) if sum(w) == weight)


def reverse_path(y: int, word: tuple[int, ...]) -> tuple[int, ...] | None:
    """Recover a literal integer path independently of the affine numerator."""
    path = [y]
    for bit in reversed(word):
        if bit:
            if (2 * path[-1] - 1) % 3:
                return None
            path.append((2 * path[-1] - 1) // 3)
        else:
            path.append(2 * path[-1])
    return tuple(reversed(path))


def forward_path(start: int, length: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Actual shortcut trajectory, including both endpoints."""
    path, word = [start], []
    for _ in range(length):
        bit = path[-1] % 2
        word.append(bit)
        path.append((3 * path[-1] + 1) // 2 if bit else path[-1] // 2)
    return tuple(path), tuple(word)


def root_bounds(value: Fraction) -> tuple[Fraction, Fraction]:
    """Outward rational square-root enclosure, verified by integer squares."""
    scale = 10**12
    lower = isqrt(value.numerator * scale * scale // value.denominator)
    exact = lower * lower * value.denominator == value.numerator * scale * scale
    return Fraction(lower, scale), Fraction(lower if exact else lower + 1, scale)


def radius_from_suffix(length: int, rho: Fraction) -> Fraction:
    """Upward dyadic rounding of 8*A*rho, capped at one."""
    target = 8 * length * rho
    radius = Fraction(1)
    while radius / 2 >= target:
        radius /= 2
    return radius


def normalized_phase_checks() -> dict[str, bool]:
    """Separate direct phases, reverse integer paths and scaled prefix sums."""
    exact = marked = original_weights = scaled = balanced = True
    lost_weight = lost_shift = lost_delta = False
    for length in range(2, 9):
        for weight in range(1, length):
            conductor = 2**length - 3**weight
            if conductor <= 0:
                continue
            delta, count = Fraction(conductor, 2**length), comb(length, weight)
            for level in range(1, weight + 1):
                modulus, k = 3**level, weight - level
                cut_counts: dict[int, int] = defaultdict(int)
                for word in words(length, weight):
                    a = [i for i, bit in enumerate(word) if bit][-level]
                    cut_counts[a] += 1
                original_weights &= (
                    all(
                        n == comb(a, k) * comb(length - a - 1, level - 1)
                        for a, n in cut_counts.items()
                    )
                    and sum(cut_counts.values()) == count
                )
                for y in range(1, length, 2):
                    if y % 3 == 0:
                        continue
                    for tau in (Fraction(1), Fraction(1, 4)):
                        direct: dict[int, Fraction] = defaultdict(Fraction)
                        for word in words(length, weight):
                            numerator = carry(word)
                            x = Fraction(numerator, conductor)
                            if (
                                numerator * pow(conductor, -1, modulus) % modulus
                                != y % modulus
                            ):
                                continue
                            a = [i for i, bit in enumerate(word) if bit][-level]
                            suffix = word[a:]
                            z = Fraction(2 ** len(suffix) * y - carry(suffix), modulus)
                            if z.denominator != 1 or z < y:
                                continue
                            path, itinerary = forward_path(z.numerator, len(suffix))
                            if (
                                path[-1] == y
                                and itinerary == suffix
                                and min(path) >= y
                                and 0 < x <= length
                            ):
                                direct[a] += Fraction(modulus, count) * tent(x - y, tau)

                        xi = wrong_weight = wrong_shift = wrong_delta = (
                            numerator_sum
                        ) = Fraction(0)
                        h = delta * tau * 2**length / modulus
                        for a in range(k, length - level + 1):
                            b = length - a
                            prefixes = words(a, k)
                            predecessors = []
                            for suffix in words(b, level):
                                if not suffix[0]:
                                    continue
                                path = reverse_path(y, suffix)
                                if path is not None and min(path) >= y:
                                    predecessors.append(path[0])
                            width = delta * tau * 2**b / modulus
                            joint = shifted = wide = Fraction(0)
                            fiber_sum: dict[int, Fraction] = defaultdict(Fraction)
                            half = a // 2
                            for prefix in prefixes:
                                value = forward(Fraction(y), prefix)
                                for z in predecessors:
                                    mass = tent(value - z, width)
                                    joint += mass
                                    shifted += tent(
                                        forward(Fraction(0), prefix) - z, width
                                    )
                                    wide += tent(value - z, tau * 2**b / modulus)
                                    numerator_sum += tent(
                                        Fraction(3**k * y + carry(prefix) - 2**a * z), h
                                    )
                                    # Evaluate the conditional merge with its literal second offset.
                                    first, second = prefix[:half], prefix[half:]
                                    slope2 = Fraction(
                                        3 ** sum(second), 2 ** len(second)
                                    )
                                    offset2 = forward(Fraction(0), second)
                                    fiber_sum[sum(first)] += tent(
                                        forward(Fraction(y), first)
                                        - (z - offset2) / slope2,
                                        width / slope2,
                                    )
                            balanced &= sum(fiber_sum.values(), Fraction(0)) == joint
                            marked &= direct[a] == Fraction(modulus, count) * joint
                            xi += joint / (2**a * width)
                            wrong_weight += joint / width
                            wrong_shift += shifted / (2**a * width)
                            wrong_delta += wide / (2**a * width)
                        scale = delta * tau * 2**length / count
                        exact &= sum(direct.values(), Fraction(0)) == scale * xi
                        scaled &= xi == numerator_sum / h
                        lost_weight |= xi != wrong_weight
                        lost_shift |= xi != wrong_shift
                        lost_delta |= xi != wrong_delta
    return {
        'proportional length identity and every fixed cut equal the direct floor phase': bool(
            exact and marked
        ),
        'proportional cut weights retain the original full word denominator': bool(
            original_weights
        ),
        'scaled carry formula cancels the apparent negative-binomial tail factor': bool(
            scaled
        ),
        'one conditional balanced merge retains both dilations and the actual offset': bool(
            balanced
        ),
        'proportional mutations detect lost length weight, endpoint shift and conductor width': bool(
            lost_weight and lost_shift and lost_delta
        ),
    }


def fractional_moment_checks() -> dict[str, bool]:
    """Exact fixed-count combinatorics and outward rational moment bounds."""
    hypergeometric = moment = constants = True
    lower2, upper2 = root_bounds(Fraction(2))
    lower3, upper3 = root_bounds(Fraction(3))
    c_upper = 1 / (2 * lower2 - 1 - upper3)
    constants &= c_upper < 11 and lower2**2 <= 2 <= upper2**2
    constants &= lower3**2 <= 3 <= upper3**2
    r_bar = Fraction(21, 40)
    r_upper = (1 + r_bar * (upper3 - 1)) / lower2
    constants &= r_upper < Fraction(223, 224)
    constants &= (r_bar / lower2) / (1 - r_upper) < 84
    constants &= 3**21 < 2**40
    for a in range(2, 15):
        for k in range(1, a + 1):
            for j in range(a):
                for t in (Fraction(1, 2), Fraction(2)):
                    expectation = sum(
                        (
                            Fraction(
                                comb(j, h) * comb(a - 1 - j, k - 1 - h),
                                comb(a - 1, k - 1),
                            )
                            * (1 + t) ** h
                            for h in range(max(0, k - a + j), min(j, k - 1) + 1)
                        ),
                        Fraction(0),
                    )
                    hypergeometric &= expectation <= (1 + t * Fraction(k, a)) ** j
    for a in range(2, 11):
        for k in range(1, a // 2 + 1):
            density = Fraction(k, a)
            r_bound = (1 + density * (upper3 - 1)) / lower2
            c_bound = (density / lower2) / (1 - r_bound)
            for y in (0, 1, 17):
                lhs = sum(
                    (root_bounds(forward(Fraction(y), w))[1] for w in words(a, k)),
                    Fraction(0),
                ) / comb(a, k)
                rhs = root_bounds(Fraction(3**k * y, 2**a))[1] + c_bound
                moment &= lhs <= rhs
    return {
        'fixed-count conditional exponential moment obeys its hypergeometric bound': bool(
            hypergeometric
        ),
        'fractional prefix moments pass outward rational square-root bounds': bool(
            moment
        ),
        'half-density and balanced central-fiber constants have rational certificates': bool(
            constants
        ),
    }


def coefficient_and_consumer_checks() -> dict[str, bool]:
    """Exact length-law identities and sparse uncapped trivial-return controls."""
    length_law = fibers = geometry = saturation = signed = True
    for k in range(1, 11):
        for bound in range(k + 1, 25):
            partial = sum(
                (Fraction(comb(a, k), 2 ** (a + 1)) for a in range(k, bound)),
                Fraction(0),
            )
            binomial_tail = sum(
                Fraction(comb(bound, j), 2**bound) for j in range(k + 1, bound + 1)
            )
            length_law &= partial == binomial_tail
        modes = [Fraction(comb(a, k), 2**a) for a in range(k, 4 * k + 2)]
        length_law &= modes[2 * k - 1 - k] == modes[2 * k - k] == max(modes)
    for n in range(1, 25):
        distribution = [
            (j, Fraction(comb(2 * n, j) ** 2, comb(4 * n, 2 * n)))
            for j in range(2 * n + 1)
        ]
        fibers &= sum(p for _, p in distribution) == 1
        fibers &= sum(j * p for j, p in distribution) == n
        fibers &= sum((j - n) ** 2 * p for j, p in distribution) == Fraction(
            n * n, 4 * n - 1
        )
        central = sum(p for j, p in distribution if 20 * abs(j - n) <= n)
        fibers &= central >= max(Fraction(0), 1 - Fraction(400, 4 * n - 1))

    for level in (64, 256, 2048):
        b, modulus = 2 * level, 3**level
        rho = Fraction(modulus, 2**b)
        suffix = (1, 0) * level
        for prefix_length in (4, 8):
            k, length = prefix_length // 2, b + prefix_length
            delta = 1 - Fraction(3 ** (level + k), 2**length)
            tau = radius_from_suffix(length, rho)
            width = delta * tau / rho
            geometry &= 8 * length * rho <= tau < 16 * length * rho < 1
            geometry &= 4 * length <= width < 16 * length
            geometry &= (
                delta * 2**length * tau / modulus >= 4 * length * 2**prefix_length
            )
            mass = Fraction(0)
            for prefix in words(prefix_length, k):
                x = Fraction(carry(prefix + suffix), 2**length - 3 ** (level + k))
                error = forward(Fraction(1), prefix) - 1
                signed &= x - 1 == rho * error / delta
                signed &= tent(x - 1, tau) == tent(error, width)
                signed &= (
                    carry(prefix + suffix)
                    * pow(2**length - 3 ** (level + k), -1, modulus)
                    % modulus
                    == 1
                )
                mass += tent(error, width)
            joint = mass / comb(prefix_length, k)
            saturation &= joint >= Fraction(3, 8)
            xi = Fraction(comb(prefix_length, k), 2**prefix_length) * joint / width
            saturation &= xi >= Fraction(3, 128 * length * (prefix_length + 1))
    return {
        'negative-binomial coefficients have the exact finite tail and two stated modes': bool(
            length_law
        ),
        'balanced hypergeometric weights retain central mass and outer singleton fibers': bool(
            fibers
        ),
        'half-density suffix radius is uncapped and coarse in the large literal controls': bool(
            geometry
        ),
        'literal trivial repetitions retain the signed phase and polynomial central mass': bool(
            saturation and signed
        ),
    }


def first_entrance_checks() -> dict[str, bool]:
    """Literal first entrances, their exact product bound, and return mutation."""
    products = separation = distinct = True
    witnesses = 0
    for start in range(3, 512, 2):
        values, exponents = [start], []
        for _ in range(8):
            value, exponent = 3 * values[-1] + 1, 0
            while value % 2 == 0:
                value //= 2
                exponent += 1
            values.append(value)
            exponents.append(exponent)
            y, m = values[-1], len(exponents)
            if min(values[:-1]) <= y:
                continue
            witnesses += 1
            distinct &= len(set(values[:-1])) == m
            rho = Fraction(3**m, 2 ** sum(exponents))
            factor = Fraction(1)
            envelope = Fraction(1)
            for j, z in enumerate(sorted(values[:-1]), start=1):
                distinct &= z >= y + 2 * j
                factor *= 1 + Fraction(1, 3 * z)
                envelope *= 1 + Fraction(1, 3 * (y + 2 * j))
            products &= y == rho * start * factor
            products &= factor <= envelope and envelope**6 <= 1 + Fraction(2 * m, y)
            separation &= (rho * start) ** 6 * (1 + Fraction(2 * m, y)) >= y**6
    # A first-entrance estimate must not be substituted for a full return law.
    returned = reverse_path(1, (1, 0))
    mutation = returned == (1, 2, 1)
    mutation &= returned is not None and returned[0] == 1
    mutation &= tent(forward(Fraction(1), (1, 0)) - 1, Fraction(16)) == 1
    # A nonperiodic literal first entrance with a separated central window.
    z, suffix = (2**12 - 1) // 3, (1,) + (0,) * 11
    path, itinerary = forward_path(z, 12)
    separated_fixture = path[-1] == 1 and itinerary == suffix and min(path[:-1]) > 1
    length, rho = 16, Fraction(3, 2**12)
    delta = 1 - Fraction(3**3, 2**length)
    width = delta * radius_from_suffix(length, rho) / rho
    separated_fixture &= (1 / (2 * width * rho)) ** 6 >= 3
    separated_fixture &= all(
        tent(forward(Fraction(1), u) - z, width) == 0 for u in words(4, 2)
    )
    return {
        'literal first entrances have distinct odd states and the exact product telescope': bool(
            witnesses > 100 and distinct and products
        ),
        'first-entrance height separation holds with its polynomial product remainder': bool(
            separation and separated_fixture
        ),
        'return mutation detects the predecessor omitted by a first-entrance-only bound': bool(
            mutation
        ),
    }


def proportional_prefix_checks() -> dict[str, bool]:
    """Run each finite control once, without an external-data dependency."""
    return {
        **normalized_phase_checks(),
        **fractional_moment_checks(),
        **coefficient_and_consumer_checks(),
        **first_entrance_checks(),
    }
