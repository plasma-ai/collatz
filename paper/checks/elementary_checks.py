"""Check the arrival example and finite arithmetic for sparse values and rising blocks.

Run with python3 -IB elementary_checks.py. All logarithm bounds use exact
fractions. The separate certificate for the moment operator is outside this
check.
"""

from __future__ import annotations

import math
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
    for i in range(1, 24):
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

    # append a final zero and compute N directly from the earlier odd positions
    rows = []
    for i in range(1, 24):
        m = ceilings[i - 1]
        d = 2**i - 3**m
        n = sum(2**j * 3 ** (m - ceilings[j + 1]) for j in range(i - 1) if bits[j])
        if 0 < 3 * d <= n:
            last = (n - 3 * d) // 2**i
            residues = [(n - 2**i * delta) % d for delta in range(last + 1)]
            assert residues and 0 not in residues
            rows.append((i, m, d, n, residues))
    assert rows == [
        (5, 3, 5, 23, [3]),
        (8, 5, 13, 319, [7, 11]),
        (10, 6, 295, 1_085, [200]),
        (13, 8, 1_631, 13_349, [301, 264]),
        (15, 9, 13_085, 44_143, [4_888]),
        (16, 10, 6_487, 148_813, [6_099, 5_433]),
        (18, 11, 84_997, 479_207, [54_222]),
        (20, 12, 517_135, 1_568_693, [17_288]),
        (21, 13, 502_829, 5_230_367, [202_077, 116_241]),
        (23, 14, 3_605_639, 16_739_677, [2_317_121]),
    ]
    count = sum(len(row[-1]) for row in rows)
    print('shortest words', *words, 'cycle rows', len(rows), 'residues', count)

    # start the large-i comparison and bound the ratio by (1 + 1/i)^2
    assert (24 + 3 * 24**2 // 2) ** 2 < 2 ** (24 - 3)
    assert 25**4 < 2 * 24**4
    assert Fraction(4, 9) < Fraction(1, 2)
    assert Fraction(2, 3) < _log_bounds(Fraction(3))[0]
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
    late = sum(time > 110 for time in times)
    assert late == 1_470_550
    print('arrivals after 110 steps', late, 'out of', size)


def _main() -> None:
    """Run the exact comparisons with assertions enabled."""
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    _arrival_times()
    _sparse_counts()
    _sparse_constants()
    _common_coefficient()
    _tangents()
    _exponents()
    _rising_words()
    print('All elementary comparisons hold.')


if __name__ == '__main__':
    _main()
