"""Exact controls for coarse_shadow_windows and coarse_cycle_consumer.

The finite descent check covers every positive start through 200000,
and the negative minimum check covers absolute values through 267. The other
checks cover words through length nine, exact named sign controls, one
large parameter cell and rational logarithm certificates. They do not
prove a uniform window or kernel estimate. Expected runtime: seconds.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb


def carry(word: tuple[int, ...]) -> int:
    """Use the closed carry sum, independently of the branch recurrence."""
    ones = [i for i, bit in enumerate(word) if bit]
    return sum(2**position * 3 ** (len(ones) - j - 1)
               for j, position in enumerate(ones))


def rational_residue(value: Fraction, modulus: int) -> int:
    """Reduce a rational whose denominator is a unit at the modulus."""
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def lattice_distance(value: Fraction, residue: int, modulus: int) -> Fraction:
    """Exact distance to the full lattice, with both adjacent translates."""
    quotient = (value - residue) / modulus
    lower = quotient.numerator // quotient.denominator
    return min(abs(value - residue - modulus * lower),
               abs(value - residue - modulus * (lower + 1)))


def literal(start: int, length: int, sign: int = 1) -> tuple[int, tuple[int, ...]]:
    """Actual shortcut branches, retaining negative as well as positive inputs."""
    value = start
    word = []
    for _ in range(length):
        bit = value % 2
        word.append(bit)
        value = (3 * value + sign) // 2 if bit else value // 2
    return value, tuple(word)


def logarithm_bounds(value: Fraction, terms: int = 96) -> tuple[Fraction, Fraction]:
    """Atanh series with its explicit rational geometric tail."""
    if value <= 0:
        raise ValueError('logarithm argument must be positive')
    z = (value - 1) / (value + 1)
    z2 = z * z
    power = z
    partial = Fraction(0)
    for j in range(terms):
        partial += 2 * power / (2 * j + 1)
        power *= z2
    tail = 2 * abs(power) / ((2 * terms + 1) * (1 - z2))
    return (partial, partial + tail) if z >= 0 else (partial - tail, partial)


def finite_descent(bound: int, sign: int = 1) -> tuple[bool, dict[str, int]]:
    """Induction certificate: each start reaches a positive smaller integer.

    A repeated value, nonpositive value or exhausted guard fails closed.
    The guard is not a mathematical premise. No convergence table is read.
    """
    checked = 0
    longest = 0
    longest_start = 1
    largest = 1
    for start in range(2, bound + 1):
        value = start
        visited = set()
        steps = 0
        while value >= start:
            if value in visited or steps >= 10000:
                return False, {'failed_start': start, 'checked': checked}
            visited.add(value)
            value = (3 * value + sign) // 2 if value % 2 else value // 2
            steps += 1
            largest = max(largest, value)
        if value <= 0:
            return False, {'failed_start': start, 'checked': checked}
        checked += 1
        if steps > longest:
            longest, longest_start = steps, start
    return True, {'checked': checked, 'longest': longest,
                  'longest_start': longest_start, 'largest': largest}


def negative_minimum_check(
    bound: int, representatives: tuple[int, ...] = (1, 5, 17)
) -> tuple[bool, dict[str, int]]:
    """Follow negative starts literally, stopping only at a known cycle point."""
    checked = 0
    for start in range(1, bound + 1):
        value = -start
        visited = set()
        while -value not in representatives:
            if value in visited or value >= 0 or len(visited) >= 10000:
                return False, {'failed_start': start, 'checked': checked}
            visited.add(value)
            value = (3 * value + 1) // 2 if value % 2 else value // 2
        checked += 1
    return True, {'checked': checked}


def constant_checks() -> dict[str, bool]:
    """Certify the strip, exponent and the three negative-suffix tests."""
    l2, u2 = logarithm_bounds(Fraction(2))
    l3, u3 = logarithm_bounds(Fraction(3))
    kappa_lo = l2 / (u3 + Fraction(1, 600000))
    kappa_hi = u2 / (l3 + Fraction(1, 600000))
    pc_lo, pc_hi = l2 / u3, u2 / l3
    lower = Fraction(63092879, 100000000)
    p = Fraction(630929, 1000000)
    lower_log, _ = logarithm_bounds(lower)
    complement_log, _ = logarithm_bounds(1 - lower)
    entropy_hi = -lower * lower_log - (1 - lower) * complement_log
    alpha_lo = 1 - entropy_hi / (lower * l3)

    # The negative-cycle expression increases in p up to k0/a0 > pc.
    bracket_lo = Fraction(63092975, 100000000)
    bracket_hi = Fraction(63092976, 100000000)
    _, log_p_hi = logarithm_bounds(bracket_hi)
    _, log_complement_hi = logarithm_bounds(1 - bracket_lo)
    negative_tests = bracket_lo < pc_lo and pc_hi < bracket_hi
    for a0, k0 in ((1, 1), (3, 2), (11, 7)):
        ratio = Fraction(a0, k0)
        upper = (log_p_hi + (ratio - 1) * log_complement_hi
                 + 4 * ratio * u2 - Fraction(76, 25) * l3)
        negative_tests &= upper < 0

    # A large cell in the actual narrow domain; no word census at this size.
    m = 1024
    a = 4 * m * m
    k = (p.numerator * a + p.denominator - 1) // p.denominator
    prefix_a, prefix_k = a - m, k - m
    suffix_weight = Fraction(1)
    for i in range(m):
        suffix_weight *= Fraction(k - i, a - i)
    large_cell = (
        kappa_hi < p < pc_lo
        and a * l2 - k * u3 >= u2
        and prefix_a * l2 - prefix_k * u3 >= u2
        and m * m <= k
        and 4 * (a + 1) < 2**m
        and suffix_weight >= p**m / 2
    )
    kernel_constant = 1 + Fraction(64 * 2**4, 1) / (1 - Fraction(1, 16))
    return {
        'coarse exponent exceeds 1/20 by rational logarithm bounds':
            lower < kappa_lo and alpha_lo > Fraction(1, 20),
        'linear-window exponent separation uses exact integer bounds':
            Fraction(3, 5) < kappa_lo < kappa_hi < Fraction(16, 25)
            and 3**30 > 2**47 and 3**5 < 2**8
            and Fraction(31, 256) < Fraction(1, 8)
            and Fraction(6, 5)**8 > 3,
        'fourth-power window tail constant is less than 1094':
            kernel_constant == Fraction(16399, 15) and kernel_constant < 1094,
        'fourth-power budget passes all three known negative-suffix rate tests':
            bool(negative_tests),
        'negative minimum thresholds have strictly positive exponent margins':
            l3 > 1 and Fraction(1, 20) - Fraction(8, 803) > Fraction(1, 25)
            and Fraction(1, 20) - Fraction(3, 302) > Fraction(1, 25)
            and 3 * 1600001 - 1 > 4800000,
        'large positive cell retains the narrow strip and actual suffix probability':
            bool(large_cell),
    }


def finite_bridge_checks() -> dict[str, bool]:
    """Check all positive word cells through length nine and all suffix cuts."""
    laws: dict[tuple[int, int], list[tuple[tuple[int, ...], int]]] = {}
    for length in range(10):
        for weight in range(length + 1):
            laws[length, weight] = []
        for word in product((0, 1), repeat=length):
            laws[length, sum(word)].append((word, carry(word)))

    normalized = addresses = intervals = centers = rotations = True
    localized = True
    recursion = True
    windows = ((Fraction(-1), Fraction(0)), (Fraction(0), Fraction(1, 2)),
               (Fraction(1, 2), Fraction(3, 2)), (Fraction(1), Fraction(3)))
    for a in range(1, 10):
        for k in range(a + 1):
            values = [Fraction(c, 2**a) for _, c in laws[a, k]]
            for left, right in windows:
                count = sum(left <= x <= right for x in values)
                via_children = 0
                if k < a:
                    via_children += sum(
                        2 * left <= Fraction(c, 2 ** (a - 1)) <= 2 * right
                        for _, c in laws[a - 1, k]
                    )
                if k:
                    via_children += sum(
                        (2 * left - 1) / 3 <= Fraction(c, 2 ** (a - 1))
                        <= (2 * right - 1) / 3
                        for _, c in laws[a - 1, k - 1]
                    )
                recursion &= count == via_children

            d = 2**a - 3**k
            if d <= 0 or not k:
                continue
            delta = Fraction(d, 2**a)
            for m in range(1, k + 1):
                q = 3**m
                cut_counts: Counter[int] = Counter()
                conditional_windows: Counter[int] = Counter()
                direct_windows = 0
                for word, s in laws[a, k]:
                    positions = [i for i, bit in enumerate(word) if bit]
                    cut = positions[-m]
                    u, v = word[:cut], word[cut:]
                    b = a - cut
                    cut_counts[b] += 1
                    beta_u = Fraction(carry(u), 2**cut)
                    beta_v = Fraction(carry(v), 2**b)
                    lambda_v = Fraction(q, 2**b)
                    lambda_u = Fraction(3 ** (k - m), 2**cut)
                    residue = rational_residue(beta_v, q)
                    x = Fraction(s, d)
                    addresses &= rational_residue(x, q) == residue
                    addresses &= (Fraction(s * pow(q, -1, d) % d, d)
                                  == ((x - residue) / q) % 1)
                    dist = lattice_distance(x, residue, q)
                    quotient = (x - residue) / q
                    lower = quotient.numerator // quotient.denominator
                    nearest = min((lower, lower + 1),
                                  key=lambda j, x=x, residue=residue, q=q:
                                  abs(x - residue - j * q))
                    y = residue + nearest * q
                    z = Fraction(2**b * y - carry(v), q)
                    center = (delta * y - beta_v) / lambda_v
                    intervals &= abs(beta_u - center) == delta * dist / lambda_v
                    centers &= z.denominator == 1
                    centers &= center == z - lambda_u * y
                    end, actual = literal(int(z), b)
                    centers &= end == y and actual == v
                    if x <= a:
                        localized &= beta_v <= a * delta and lambda_v <= a + 1
                        if dist <= 1:
                            localized &= 1 <= y <= a + 1 and y % 3 != 0 and z > 0
                        local_upper = (delta * a - beta_v) / lambda_v
                        localized &= 0 <= beta_u <= local_upper
                    direct_windows += dist <= 1
                    conditional_windows[b] += abs(beta_u - center) <= delta / lambda_v
                normalized &= sum(cut_counts.values()) == comb(a, k)
                normalized &= all(
                    cut_counts[b] == comb(a - b, k - m) * comb(b - 1, m - 1)
                    for b in range(m, a - k + m + 1)
                )
                intervals &= direct_windows == sum(conditional_windows.values())
            if 2**a >= 2 * 3**k:
                for word, _ in laws[a, k]:
                    smallest_odd = min(
                        Fraction(carry(word[i:] + word[:i]), d)
                        for i, bit in enumerate(word) if bit
                    )
                    # ln 2 < 1 makes this a stronger finite control.
                    rotations &= smallest_odd <= Fraction(k, 3)

    # Actual mod-five carry: the j=-1 interval is needed, even here.
    x = Fraction(1, 5)
    residue, q, radius = 2, 3, Fraction(3, 2)
    wrap_control = (lattice_distance(x, residue, q) == Fraction(6, 5)
                    and lattice_distance(x, residue, q) <= radius
                    and abs(x - residue) > radius)
    return {
        'unique last-ones cut retains every singleton and its exact weight': bool(normalized),
        'real interval recursion agrees with direct word carries': bool(recursion),
        'actual ternary address and major-arc dictionary on every finite cell': bool(addresses),
        'full lattice intervals and weighted window mass agree exactly': bool(intervals),
        'interval centers retain both ends of an actual integer suffix path': bool(centers),
        'localized real cut bounds suffix slopes and selects positive integer endpoints':
            bool(localized),
        'positive real rotations have a bounded minimum in the finite controls': bool(rotations),
        'mutation dropping all but the zero lattice translate is detected': bool(wrap_control),
    }


def shadow_controls() -> dict[str, bool]:
    """Literal trivial/negative cycles and exact decorated affine identities."""
    cycles = []
    cycle_values = True
    for x0, a0, k0 in ((1, 2, 1), (-1, 1, 1), (-5, 3, 2), (-17, 11, 7)):
        end, word = literal(x0, a0)
        cycle_values &= end == x0 and sum(word) == k0
        cycle_values &= carry(word) == x0 * (2**a0 - 3**k0)
        cycles.append((x0, word))
    shadows = True
    for length in range(1, 6):
        for u in product((0, 1), repeat=length):
            k = sum(u)
            lambda_u = Fraction(3**k, 2**length)
            beta_u = Fraction(carry(u), 2**length)
            for x0, word in cycles:
                for r in range(1, 5):
                    v = word * r
                    w = u + v
                    lambda_v = Fraction(3**sum(v), 2**len(v))
                    delta = 1 - lambda_u * lambda_v
                    x = Fraction(carry(w), 2**len(w) - 3**sum(w))
                    rhs = lambda_v * (beta_u - (1 - lambda_u) * x0) / delta
                    shadows &= x - x0 == rhs
                    modulus = 3**sum(v)
                    shadows &= rational_residue(x, modulus) == x0 % modulus

    # Finite parity cylinders behind the infinite height-potential obstruction.
    p = Fraction(630929, 1000000)
    cylinders = True
    for k in (41, 306):
        a = (3**k).bit_length()
        word = (1,) * k + (0,) * (a - k)
        s = carry(word)
        residue = -s * pow(3**k, -1, 2**a) % 2**a
        start = residue + 2 ** (2 * a)
        end, actual = literal(start, a)
        weight = 2**a * p**k * (1 - p)**(a - k)
        cylinders &= actual == word and Fraction(1, 2) <= Fraction(end, start) <= 2
        cylinders &= weight**25 > 3**k
    return {
        'literal positive and all three negative cycle controls are retained': bool(cycle_values),
        'decorated shadow identities retain conductor sign and actual residue': bool(shadows),
        'positive near-neutral cylinders have the predicted weighted excess': bool(cylinders),
    }


def negative_kernel_controls() -> dict[str, bool]:
    """Check the rational rotation and zero-escape inequalities, without sine rounding.

    Prefixes (10)^(r*r) are chosen for tractable exact identities. These
    controls are not a census in the asymptotic narrow-density cells.
    """
    rotation = escape = True
    for x0, a0, k0 in ((-1, 1, 1), (-5, 3, 2), (-17, 11, 7)):
        b, c = 2**a0, 3**k0
        rho = Fraction(c, b)
        eta = Fraction(1, 8 * (b + c))
        for r in (64, 128):
            prefix_count = r * r
            lambda_u = Fraction(3, 4)**prefix_count
            a = 2 * prefix_count + r * a0
            delta = 1 - lambda_u * rho**r
            d0 = rho**r * (1 - lambda_u) * (1 - x0) / delta
            bound = 2 * (a - x0)
            j_max = 0
            c_power = 1
            while c_power <= bound * rho**r + 4:
                j_max += 1
                c_power *= c
            escape &= (0 < j_max < r and d0 <= bound * rho**r
                       and c_power <= c * (bound + 4) * rho**r
                       and bound * Fraction(1, 2**(a0 * (r - j_max))) <= 2 * eta / 3)
            good = False
            for j in range(j_max + 1):
                # Affine composition v^j, u, v^(r-j), with beta_v=x0*(1-lambda_v).
                beta_first = x0 * (1 - rho**j)
                beta_middle = lambda_u * beta_first + (1 - lambda_u)
                beta_full = rho**(r-j) * beta_middle + x0 * (1 - rho**(r-j))
                x = beta_full / delta
                distance = rho**(-j) * d0
                q = c**(r-j)
                rotation &= (x - x0 == distance and x > 0
                             and rational_residue(x, q) == x0 % q)
                centered = lattice_distance(distance / 4, 0, 1)
                if centered >= eta:
                    phase = (q // 4 + 1) * distance / q
                    good |= (lattice_distance(phase, 0, 1) >= eta / 2
                             and distance / q <= 2 * eta / 3)
            escape &= good
    return {
        'negative suffix rotations preserve the real distance and actual modular address':
            bool(rotation),
        'finite rotation argument escapes oscillating kernel zeros with rational margins':
            bool(escape),
    }


def coarse_shadow_checks() -> dict[str, bool]:
    """Return substantive finite controls to the owning evidence entry point."""
    passed, details = finite_descent(200000)
    mutation, mutation_details = finite_descent(5, sign=-1)
    negative, negative_details = negative_minimum_check(267)
    negative_mutation, negative_mutation_details = negative_minimum_check(5, (1,))
    checks = {
        'every positive start through 200000 has a literal descent certificate':
            passed and details.get('checked') == 199999,
        'mutation of the additive offset fails the finite descent certificate':
            not mutation and mutation_details.get('failed_start') == 5,
        'every negative start through absolute value 267 reaches a known cycle':
            negative and negative_details.get('checked') == 267,
        'omitting the negative five-cycle fails its literal minimum certificate':
            not negative_mutation and negative_mutation_details.get('failed_start') == 5,
    }
    checks.update(constant_checks())
    checks.update(finite_bridge_checks())
    checks.update(shadow_controls())
    checks.update(negative_kernel_controls())
    return checks
