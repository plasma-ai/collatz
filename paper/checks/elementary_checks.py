"""Check finite estimates on arrivals, inverse levels, block counts cycles and orbits.

Run with python3 -IB elementary_checks.py. All logarithm bounds use exact
fractions. The separate certificate for the moment operator is outside this
check.
"""

from __future__ import annotations

import math
import re
from fractions import Fraction

# read each column of lem_irrationality_log3_2 as (10**6 u_i, a_i, b_i, g_i)
_FACTORS = (
    (499_461, 1, 49, 1_176),
    (499_698, 1, 25, 1_200),
    (497_517, 1, 0, 1_225),
    (604, 3, 35, 280),
    (473, 71, 735, 3_920),
    (841, 121, 1_225, 29_400),
    (1_406, 113, 1_225, 19_600),
)


def _log_bounds(value: Fraction, *, degree: int = 63) -> tuple[Fraction, Fraction]:
    """Bound ln(value) by the odd partial sum and the geometric tail."""
    assert value >= 1
    t = (value - 1) / (value + 1)
    lower = sum(2 * t**i / i for i in range(1, degree + 1, 2))
    upper = lower + 2 * t ** (degree + 2) / ((degree + 2) * (1 - t**2))
    return lower, upper


def _floor(lower: Fraction, upper: Fraction) -> int:
    """Certify the floor of 10**10 times a quantity from both endpoints."""
    result = lower * 10**10 // 1
    assert lower <= upper and result == upper * 10**10 // 1
    return result


def _sparse_counts() -> None:
    """Check C1-C5 in order and the induction in lem_sparse_counting."""
    assert 3**5 < 2**8 and 2**19 < 3**12
    assert 2**47 < 3**30
    assert 12**24 < 2**19 * 7**24
    assert 50**10 < 2**9 * 27**10
    assert 3**306 < 2**485
    left = 485**9_700
    right = 2**9_215 * 306**6_120 * 179**3_580
    assert 10**26_051 <= left < right < 10**26_052
    assert Fraction(5, 8) < Fraction(306, 485) < Fraction(12, 19) < Fraction(2, 3)
    assert Fraction(47, 30) - Fraction(2, 3) == Fraction(9, 10)
    assert Fraction(19, 12) - Fraction(2, 3) == Fraction(11, 12)
    assert Fraction(4, 5) * Fraction(5, 8) == Fraction(1, 2)
    assert Fraction(12, 19) / (1 - Fraction(12, 19)) == Fraction(12, 7)

    # bound the induction step and check the first-return correction
    r = Fraction(27, 50)
    assert 3 * r / 2 < 1 and 7 * r**2 + 2 < 5
    assert 3**17 < 2**27
    assert 2 * 29**20 > 30**20 and 15 * (1 - Fraction(29, 30)) == Fraction(1, 2)
    assert 5**20 < 2**47 and 3**53 > 2**84
    assert Fraction(53**53 * 31**31, 42**84) < Fraction(37, 2)
    assert Fraction(37, 2) ** 46 < 5**84
    print('C1-C5, 26,052 digits on each side of C5, induction and k = 46, 47 pass.')


def _sparse_constants() -> None:
    """Check the entropy threshold, moment parameters and sparse_values_constants."""
    log2, log3 = _log_bounds(Fraction(2)), _log_bounds(Fraction(3))
    low, high = log2[0] / log3[1], log2[1] / log3[0]
    assert Fraction(306, 485) < low < high < Fraction(53, 84) < Fraction(12, 19)

    # enclose lambda on a rational grid and use increasing 1 - H_2(p) for p > 1/2
    a = low * 10**14 // 1
    assert a == high * 10**14 // 1
    eta = []
    for i in (0, 1):
        p = Fraction(a + i, 10**14)
        assert p > Fraction(1, 2)
        entropy = p * _log_bounds(1 / p)[1 - i]
        entropy += (1 - p) * _log_bounds(1 / (1 - p))[1 - i]
        eta.append(1 - entropy / log2[i])
    assert Fraction(1, 20) < eta[0] < eta[1] < Fraction(1, 10)
    assert 10 / eta[0] < 200 and 10 / (3 * eta[0]) < 67

    # compare the logarithms at both rounding boundaries for 9.6
    log10 = _log_bounds(Fraction(10))
    assert _log_bounds(Fraction('9.55'))[1] < log10[0] * (1 / eta[1] - 19)
    assert log10[1] * (1 / eta[0] - 19) < _log_bounds(Fraction('9.65'))[0]
    print('floor(10^10 eta)', _floor(*eta), 'and 9.55 < 10^(1/eta - 19) < 9.65')

    # verify only the scalar inputs to lem_sparse_certificate
    u, v, j, d = 41, 25, 12, 11
    p0, q0 = 2_307_770_049, 10**6
    assert (v**2, u**2, u * v) == (625, 1_681, 1_025)
    assert (2 ** (d - 1), 2**d, 2 ** (d + 1)) == (1_024, 2_048, 4_096)
    assert 1_024 * 2_048 == 2**21 and pow(3, 1_024, 4_096) == 1
    assert q0**j == 10**72 and v**2 * q0 == 625_000_000
    mu, omitted = Fraction(j + 1, 2 * j), Fraction(j - 1, 2 * j)
    assert (mu, omitted) == (Fraction(13, 24), Fraction(11, 24))
    log_rate = _log_bounds(Fraction(p0, v**2 * q0))
    log_z = _log_bounds(Fraction(u, v))
    f = [log_rate[i] / (2 * log2[1 - i]) for i in (0, 1)]
    sigma = [log_z[i] / log3[1 - i] for i in (0, 1)]
    s0 = [(f[i] - sigma[1 - i]) / mu for i in (0, 1)]
    floors = _floor(*f), _floor(*sigma), _floor(*s0)
    assert floors == (9_422_856_915, 4_502_919_245, 9_082_961_851)
    assert 1 / low < 2 and mu - omitted * (1 / low - 1) > Fraction('0.27')
    assert sigma[0] - omitted * s0[1] > Fraction('0.033')
    assert 0 < s0[0] < s0[1] < Fraction('0.9083') < Fraction(10, 11)
    assert s0[1] < Fraction(11, 12) < 1 - eta[1]
    print('floors at 10^10 for f, varsigma, s_0', floors)


def _common_coefficient() -> None:
    """Check the table and denominator clearing in lem_irrationality_log3_2."""
    delta = 840
    k = 70 * delta
    assert k == 58_800 == 2**4 * 3 * 5**2 * 7**2 and delta == 12 * 70
    assert sum(weight for weight, _, _, _ in _FACTORS) == 1_500_000
    n = 2_000_000
    powers = [n * Fraction(weight, 10**6) for weight, _, _, _ in _FACTORS]
    assert all(m % 2 == 0 for m in powers)
    assert 2 * sum(powers) == 3 * n and 3 * n - 2 * (n + 1) == n - 2
    for weight, a, b, g in _FACTORS:
        assert weight > 0 and a > 0 and math.gcd(1_225 * a - b, k) == g

    # compute the exponents in the quotient before multiplying by Q, per million
    exponents = []
    for prime, power in ((2, 4), (3, 1), (5, 2), (7, 2)):
        exponent = -power * 10**6
        for weight, _, _, g in _FACTORS:
            while g % prime == 0:
                g //= prime
                exponent += weight
        exponents.append(exponent)
    assert exponents == [-490_974, 0, 1, 0]
    assert all(delta % x == 0 and delta % (70 - x) == 0 for x in (35, 40, 42))
    ratios = [Fraction(x, 70 - x) for x in (35, 40, 42)]
    assert ratios[1] / ratios[0] == Fraction(4, 3)
    assert ratios[2] / ratios[1] == Fraction(9, 8)

    # compare coefficients of ln 2 and ln 3 on the two basis vectors (j,h)
    for j, h in ((1, 0), (0, 1)):
        u, v = 3 * j - 2 * h, 2 * j - h
        assert (2 * u - 3 * v, -u + 2 * v) == (-h, j)
    print('prime exponents at 2, 3, 5, 7 before Q per million', exponents)


def _reduced_log(value: Fraction) -> tuple[Fraction, Fraction]:
    """Enclose the logarithm with degree 25 after reduction to [1, 2)."""
    assert value > 0
    k = value.numerator.bit_length() - value.denominator.bit_length()
    if value < Fraction(2) ** k:
        k -= 1
    q = value / Fraction(2) ** k
    assert 1 <= q < 2 and abs(k) <= 18
    low, high = _log_bounds(q, degree=25)
    shifts = [k * x for x in _log_bounds(Fraction(2), degree=25)]
    return low + min(shifts), high + max(shifts)


def _value(t: Fraction) -> tuple[Fraction, Fraction]:
    """Enclose F at t and check the uniform error stated in the paper."""
    error = Fraction(2, 27 * 3**27) / (1 - Fraction(1, 9))
    error *= (1 + 18) * (1 + Fraction(3, 2))
    assert error < Fraction(1, 10**12)

    # retain the one-sided remainders to resolve floors close to a decimal boundary
    low, high = _reduced_log(abs(1_225 - t))
    low, high = -high, -low
    for weight, a, b, _ in _FACTORS:
        left, right = _reduced_log(abs(a * t - b))
        low += Fraction(weight, 10**6) * left
        high += Fraction(weight, 10**6) * right
    assert high - low <= error
    return low, high


def _tangents() -> None:
    """Verify all six tangent bounds and both point bounds."""
    roots = sorted(Fraction(b, a) for _, a, b, _ in _FACTORS)
    assert roots == [
        0,
        Fraction(1_225, 121),
        Fraction(735, 71),
        Fraction(1_225, 113),
        Fraction(35, 3),
        25,
        49,
    ]
    assert roots[5] == (40 - 35) ** 2
    assert roots[6] == (42 - 35) ** 2
    assert Fraction(_FACTORS[2][0], 10**6 * 49**2) > Fraction(1, 1_176**2)
    tests = (
        ('9.842169', '-2.7623707'),
        ('10.266232', '-2.7630050'),
        ('10.535428', '-2.7623707'),
        ('11.190122', '-2.7623695'),
        ('11.771721', '-2.7648446'),
        ('38.931791', '-2.7623897'),
    )
    print('t and floors at 10^10 for F, derivative, tangent bound, unused margin')
    values, tangents = [], []
    for i, (point, bound) in enumerate(tests):
        t = Fraction(point)
        assert roots[i] < t < roots[i + 1]
        low, high = _value(t)
        derivative = 1 / (1_225 - t)
        for weight, a, b, _ in _FACTORS:
            derivative += Fraction(weight, 10**6) * a / (a * t - b)
        offset = 49 * abs(derivative)
        assert Fraction(bound) - Fraction(1, 10**7) < low + offset
        assert high + offset < Fraction(bound)
        values.append(low)
        tangents.append(high + offset)
        margin = Fraction(bound) - offset
        print(
            point,
            _floor(low, high),
            derivative * 10**10 // 1,
            _floor(low + offset, high + offset),
            _floor(margin - high, margin - low),
        )

    # compare the two suprema using both point values and gapwise upper bounds
    assert max(tangents[:5]) < Fraction('-2.762368')
    assert tangents[5] < Fraction('-2.762389')
    assert values[5] > Fraction('-2.762390')
    assert values[3] > Fraction('-2.762370')
    assert values[3] - tangents[5] > Fraction('0.0000200')
    assert max(tangents[:5]) - values[5] < Fraction('0.0000204')
    t, width = Fraction(tests[3][0]), Fraction(1, 10**8)
    assert min(abs(t - root) for root in roots) > Fraction('0.3') + width
    assert Fraction(3, 2) / Fraction('0.3') + Fraction(1, 1_176) < 6
    assert values[3] - 6 * width > Fraction('-2.762371')
    assert t + width < 16 and width / (8 * 1_225) > Fraction(1, 10**12)
    assert 1_225 - roots[-1] == 1_176 > max(40 - 35, 42 - 40)

    # check the circle for the residue at zero
    s = Fraction('25.2')
    assert s < 35 - 7 and 35 + 7 < 70 and 70 + s > 1
    assert (35 + s) ** 2 == Fraction('3624.04')
    low, high = _value((35 + s) ** 2)
    assert high < Fraction('4.513285')
    print('floor(10^10 F(3624.04))', _floor(low, high))


def _exponents() -> None:
    """Check the extraction of 4.12 and the costs in prop_rising_strip_motion."""
    log2 = _log_bounds(Fraction(2))
    rate = [1 + Fraction('0.490974') * x for x in log2]
    assert Fraction('1.340317') < rate[0] <= rate[1] < Fraction('1.3403175')
    assert log2[1] < Fraction('0.6932')
    assert _log_bounds(Fraction(70))[1] < 5
    log10 = _log_bounds(Fraction(10))
    assert 2 < log10[0] <= log10[1] < 3
    assert (
        Fraction(5, 10**18)
        + Fraction('0.490974') * Fraction('0.6932')
        + 1
        + Fraction('0.15') / 36**3
        + Fraction(54, 10**9)
        < Fraction('1.34035')
    )
    assert Fraction('2.762389') - Fraction('2.762371') == Fraction('0.000018')
    assert Fraction('2.762368') - Fraction('1.34035') == Fraction('1.422018')
    assert Fraction('1.422018') - Fraction('1.422') == Fraction('0.000018')
    assert Fraction('2.762371') + Fraction('4.513285') == Fraction('7.275656')
    kappa = Fraction('4.12')
    assert 1 / (2 * kappa) == Fraction(25, 206)
    exponent = Fraction('7.275656') / Fraction('1.422') - 1
    assert exponent == Fraction(731_707, 177_750) < kappa
    print('floor(10^10 lim ln(D)/n)', _floor(*rate), 'exponent', exponent)

    # compare exponents of b = ln B
    assert 30 / kappa > 7 > kappa
    assert 4 + kappa == Fraction('8.12')
    assert (4 + kappa) / 2 == Fraction('4.06')

    # count coefficients and equations in rising_strip_fraction
    cutoff = Fraction(3, 4)
    unknowns = 2 * 20 * cutoff
    equations = 2 * 26 * (1 - cutoff)
    assert (unknowns, equations) == (30, 13)
    assert 10 * unknowns > 13 * equations
    assert 8 * (1 - cutoff) == 2
    assert 2 * (20 + 26) < 10**4
    assert 25 < 1000 * log2[0]

    # count distinct roots lost to a resultant in rising_recover_factors
    specialization = 12
    assert specialization - 2 > 2 + 2


def _rising_words() -> None:
    """Recover the shortest words and the complete table in lem_rising_cycles."""
    ceilings = [0]
    for i in range(1, 32):
        m = ceilings[-1]
        while 3**m < 2**i:
            m += 1
        ceilings.append(m)
    assert ceilings[1:12] == [1, 2, 2, 3, 4, 4, 5, 6, 6, 7, 7]
    bits = [ceilings[i + 1] - ceilings[i] for i in range(23)]
    words = []
    for h in range(2, 12):
        if all(ceilings[j] + ceilings[h - j] == ceilings[h] + 1 for j in range(1, h)):
            words.append(''.join(map(str, bits[: h - 1])) + '1')
    assert words == ['111', '11011011011']

    # At the first crossing append a final zero for a rise and a one for a fall.
    # Compute N directly from the odd positions, including the last bit if odd.
    rows = []
    for sign in (1, -1):
        crossing = int(sign == -1)
        counts = [0, *(h - crossing for h in ceilings[1:])]
        for i in range(1, 32):
            m = counts[i - 1] + crossing
            if m != ceilings[i] - 1 + crossing:
                continue
            prefix = [*counts[:i], m]
            odd = [j for j in range(i) if prefix[j] < prefix[j + 1]]
            numerator = sum(2**j * 3 ** (m - prefix[j + 1]) for j in odd)
            denominator = abs(2**i - 3**m)
            for delta in range(i):
                a, remainder = divmod(numerator - 2**i * delta, denominator)
                if remainder or a <= 0:
                    continue
                site = sign * a
                for j in range(i):
                    bit = site % 2
                    assert bit == prefix[j + 1] - prefix[j]
                    site = (3**bit * site + bit) // 2
                assert site == sign * a + delta
                rows.append((sign, i, a, delta))
    assert rows == [
        (1, 2, 1, 0),
        (-1, 1, 1, 0),
        (-1, 3, 10, 0),
        (-1, 3, 2, 1),
        (-1, 11, 14, 4),
    ]
    print('shortest words', *words, 'signed crossings', len(rows))

    # Start the large-i comparison for both parities of i.
    for i in (32, 33):
        assert 12 * i**2 + 3 * i < 2 ** ((i - 2) // 2)
        assert (i + 2) ** 2 < 2 * i**2
    assert _log_bounds(Fraction(3))[0] > 1
    assert all((3**m + 1) % 8 != 0 for m in (1, 2)) and 3**2 % 8 == 1


def _arrival_times() -> None:
    """Count the late first visits in arrival_time_centring by first descent."""
    size = 2**22
    times = [0] * (size + 1)
    for start in range(2, size + 1):
        site = start
        steps = 0
        while site >= start:
            site = (3 * site + 1) // 2 if site % 2 else site // 2
            steps += 1
        times[start] = steps + times[site]
    assert max(times[1:33]) == times[27] == 70
    assert 100**5 < 2**8 * 33**5
    assert 3**12 > 2**19
    late = sum(time > 110 for time in times)
    assert late == 1_470_550
    print('arrivals after 110 steps', late, 'out of', size)


def _moving_ones() -> None:
    """Check the integer comparisons and all displacements in the remaining cells."""
    assert 3**848 > 28**10 * 848**133
    cells = [
        (odd, period)
        for odd in range(4, 424)
        for period in range(odd + 1, 2 * odd)
        if math.gcd(odd, period) == 1
        and 3 ** ((odd + 4) // 5) * abs(2**period - 3**odd) <= 14 * max(2**period, 3**odd)
    ]
    assert len(cells) == 37
    assert [(k, n) for k, n in cells if k > 10] == [
        (11, 17), (11, 18), (12, 19), (13, 20), (13, 21),
        (14, 23), (15, 23), (17, 27), (19, 30),
    ]
    singles = 0
    doubles = 0
    hits = []
    for odd, period in cells:
        denominator = 2**period - 3**odd
        for first in range(odd):
            moves = [{first: shift} for shift in (-2, -1, 1, 2)]
            singles += len(moves)
            for second in range(first + 1, odd):
                moves.extend({first: a, second: b} for a in (-1, 1) for b in (-1, 1))
                doubles += 4
            for changes in moves:
                heights = [i * period // odd + changes.get(i, 0) for i in range(odd)]
                total = sum(3 ** (odd - 1 - i) * 2 ** (2 + height) for i, height in enumerate(heights))
                if total % denominator:
                    continue
                heights.append(heights[0] + period)
                gaps = tuple(heights[i + 1] - heights[i] for i in range(odd))
                start, remainder = divmod(total, denominator * 2 ** (2 + heights[0]))
                assert remainder == 0
                hits.append((odd, period, changes, gaps, start))
    assert (singles, doubles) == (1_332, 6_204)
    assert hits == [
        (5, 8, {0: 1, 2: -1}, (0, 1, 2, 2, 3), 14),
        (5, 8, {1: 2}, (3, 0, 1, 2, 2), 37),
        (5, 8, {1: -1, 2: 1}, (0, 4, 0, 2, 2), 28),
        (5, 8, {1: -1, 4: -1}, (0, 3, 1, 1, 3), 20),
        (5, 8, {2: 1, 4: 1}, (1, 3, 0, 3, 1), 35),
    ]
    print('Christoffel displacements', singles + doubles, 'tests, all five hits have zero gaps')


def _pruned_levels() -> None:
    """Check ph_pruning and ph_pruning_visits, including the short cycles."""
    zeros = {
        1: (9, {5}),
        2: (9, {5, 7}),
        3: (27, {7, 8, 16, 25}),
        4: (81, {4, 31, 53, 58}),
        5: (81, {67}),
    }
    row = {1: 1, 2: 1}
    minima = [min(row.values())]
    for k in range(1, 12):
        modulus = 3**k
        previous = row
        row = {}
        for z in range(1, 3 * modulus):
            if z % 3 == 0:
                continue
            value = previous[2 * z % modulus]
            if z % 9 == 5:
                value -= 1
            elif z % 3 == 2:
                value += previous[((2 * z - 1) // 3) % modulus]
            row[z] = value
        minima.append(min(row.values()))
        if k in zeros:
            period, residues = zeros[k]
            assert all((value == 0) == (z % period in residues) for z, value in row.items())
    assert minima == [1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 3, 4]

    roots = (-1, 1, 2, -5, -7, -10)
    candidates = set()
    for k in range(1, 10):
        for word in range(2**k):
            odd = [i for i in range(k) if word & (1 << i)]
            numerator = sum(2**i * 3**b for b, i in enumerate(reversed(odd)))
            z, remainder = divmod(numerator, 2**k - 3 ** len(odd))
            if remainder == 0 and z % 3:
                candidates.add(z)
    assert candidates == set(roots)
    extra = {(3, -1), (4, -1), (5, 2), (6, 1), (6, -7)}
    for k in range(1, 8):
        differences = []
        for z in roots:
            level = {z}
            for _ in range(k):
                level = {2 * y for y in level} | {(2 * y - 1) // 3 for y in level if y % 3 == 2}
                level.discard(z)
            value = 2 * sum(x % 3 != 0 for x in level) - len(level)
            differences.append(value)
            assert value >= 0
            period, residues = zeros.get(k, (1, set()))
            assert (value == 0) == ((k, z) in extra or z % period in residues)
        if k == 6:
            assert differences == [1, 0, 1, 4, 0, 2]
        if k == 7:
            assert differences == [1, 1, 2, 2, 3, 3]


def _conditional_counts() -> None:
    """Check the two integer comparisons in ph_exact_counts."""
    for t, lengths in [(14, (181_043, 181_777)), (15, (393_219, 389_521))]:
        sizes = [math.comb(t, r) for r in range(t + 1)]
        positions = math.prod(size**size for size in sizes)
        residues = 3 ** (t * 2 ** (t - 1))
        assert (positions.bit_length(), residues.bit_length()) == lengths
        if t == 14:
            assert positions < residues
        else:
            assert positions > residues


def _signed_cylinders() -> None:
    """Check the eight-trit bounds in ph_bias_signs by the first-step equations."""
    # on the doubling cycle of units solve 4v(a) = 3v(2a) + rhs(a)
    def solve(rhs: list[int], order: list[int], factor: int) -> list[int]:
        total = 0
        for k, a in enumerate(reversed(order)):
            total = 3 * total + 4**k * rhs[a]
        start, rem = divmod(total, factor)
        assert rem == 0
        values = [0] * len(rhs)
        current = start
        for a in reversed(order):
            current, rem = divmod(3 * current + rhs[a], 4)
            assert rem == 0
            values[a] = current
        assert current == start
        return values

    # scale the probability by D and the signed mass by 4D**2
    mass = [1]
    signed = [0]
    denominator = 1
    for n in range(1, 9):
        modulus = 3**n
        period = 2 * 3 ** (n - 1)
        order = [pow(2, i, modulus) for i in range(period)]
        factor = 4**period - 3**period
        denominator *= factor
        odd = [0] * modulus
        derivative = [0] * modulus
        for a in range(2, modulus, 3):
            child = ((2 * a - 1) // 3) % len(mass)
            odd[a] = factor * mass[child]
            derivative[a] = factor**2 * signed[child]
        mass = solve(odd, order, factor)
        for a in order:
            derivative[a] += 3 * denominator * (odd[a] - mass[2 * a % modulus])
        signed = solve(derivative, order, factor)
        assert sum(mass) == denominator and sum(signed) == 0

    assert 1_000 * signed[1_564] < -919 * 4 * denominator * mass[1_564]
    assert 1_000 * signed[3_077] > 1_008 * 4 * denominator * mass[3_077]


def _crossing_overlap() -> None:
    """Check the two subsequences in ph_site_oscillation."""
    length = 20
    modulus = 3**4
    shift = pow(4, -1, modulus)
    inverse = pow(2**length, -1, modulus)
    counts = [0] * modulus

    # after j letters, power is 3**k and the partial offset is numerator / 2**j
    def extend(j: int, power: int, numerator: int) -> None:
        if j == length:
            if power >= modulus:
                counts[numerator * inverse % modulus] += 1
            return
        extend(j + 1, power, 2 * numerator)
        if 3 * power < 2 ** (j + 1):
            extend(j + 1, 3 * power, 2 * numerator + power)

    extend(0, 1, 0)
    common = sum(min(counts[z], counts[(z + shift) % modulus]) for z in range(1, modulus, 3))
    omitted = sum(math.comb(length, i) for i in range(4))
    assert (common, omitted) == (75_733, 1_351)
    assert Fraction(common + omitted, 2**length) < Fraction(37, 500)

    lower, _ = _log_bounds(Fraction(4, 3))
    _, upper = _log_bounds(Fraction(2))
    assert Fraction(3, 25) * lower - Fraction(7, 256) > Fraction(37, 1_000) * (upper - Fraction(1, 2))


def _composition_counts() -> None:
    """Check the two cutoffs following ph_word_density at mean gap two."""
    assert math.comb(15, 7) < 3**8
    assert math.comb(17, 8) > 3**9
    assert 2 * math.comb(22, 10) < 3**13
    assert 2 * math.comb(24, 11) > 3**14


def _wooley_products() -> None:
    """Check the examples in wo_section and after wo_irreducible."""
    for n, sites in [
        (41, (7, 55, 83, 175, 263, 1975, 2963, 127, 191)),
        (20, (7, 7, 11, 17, 55, 65, 83)),
    ]:
        assert math.prod(Fraction(3 * d + 1, 2 * d) for d in sites) == n
    for n, k in [(5, 3), (10, 5)]:
        assert Fraction(11, 7) ** k < n < Fraction(3, 2) ** (k + 1)


def _least_rational_path() -> None:
    """Check the depth-sixteen height after ratio_predictor."""
    depth = 16
    modulus = 8**depth
    residues = [0]
    for i in range(depth):
        shift = 8**i * pow(9, -i - 1, modulus)
        residues += [(h - shift) % modulus for h in residues]

    assert len(set(residues)) == 2**depth
    start = min(h or modulus for h in residues)
    assert start == 891_711_488

    height = start
    for _ in range(depth):
        bit = -height % 8
        assert bit in (0, 1)
        height = (9 * height + bit) // 8


def _class_transpositions() -> None:
    """Check the short orbits and the words in pair_periods."""
    for n in range(1, 22, 2):
        for _ in range(14):
            if n == 1:
                break
            n = n // 2 if n % 2 == 0 else (3 * n + 1) // 2
        assert n == 1

    paths = (
        (1, 3, 'D6f'),
        (1, 19, 'DFD5fD4f'),
        (19, 21, 'D2FD5fD2fDf'),
        (3, 23, 'DFD5fD3fD4FD5fD3f2d3'),
        (19, 17, 'D2FDFD5F2d8Fd8Fd10fdfd'),
        (3, 25, 'D3F2D5fD4fDFD5fD6f2d5Fd5fd'),
        (3, 15, 'D16FD5fD3fD6fD5f2d8f'),
        (15, 9, 'DFD5fD6fDfDf'),
        (1, 5, 'D5F2D5fD14fD2FD5fDfDfD3fD5f2d8Fd5fd'),
        (17, 7, 'FD4FD5fD5F2d6Fd5fD5F2d12FdFd3FdFd5fd2Fd2Fd5fd5Fd4Fd5fd4Fd5f2'),
        (7, 11, 'FD5fD3F2d3FD3F2d9Fd5f2D3F2d3Fd4Fd4Fd5f3dFd5fDFD5fD2f2d2'),
        (
            11,
            13,
            'D2F2d2Fd5fD3F2d7FdFd4F2d3FdFdFd5fd8FdFdFd8Fd2Fd14Fd5f2DF2d2Fd4Fd5f2d6',
        ),
        (7, 9143, 'DFD5F2d7F2dFd2Fd4Fd5f2d4Fd5fDFD4F2d4Fd3FdFd5fd7Fd5fD3F2d10f'),
        (9143, 27, 'D4F2d4FdFd5fd3Fd4Fd5f2d2FD3F2d3Fd3Fd5F2d9Fd4Fd5f2d5fd2'),
    )
    reached = {1}
    for start, end, word in paths:
        assert start in reached
        y = start
        for letter, count in re.findall(r'([DFdf])([0-9]*)', word):
            for _ in range(int(count or 1)):
                if letter == 'D':
                    y *= 2
                elif letter == 'F':
                    y = 31 * y - 29
                elif letter == 'd':
                    assert y % 2 == 0
                    y //= 2
                else:
                    assert (y + 29) % 31 == 0
                    y = (y + 29) // 31
                assert y > 0
        assert y == end
        reached.add(y)
    assert set(range(1, 28, 2)) <= reached


def _main() -> None:
    """Run the exact comparisons with assertions enabled."""
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    _arrival_times()
    _pruned_levels()
    _conditional_counts()
    _signed_cylinders()
    _crossing_overlap()
    _composition_counts()
    _wooley_products()
    _sparse_counts()
    _sparse_constants()
    _common_coefficient()
    _tangents()
    _exponents()
    _rising_words()
    _moving_ones()
    _least_rational_path()
    _class_transpositions()
    print('All elementary comparisons hold.')


if __name__ == '__main__':
    _main()
