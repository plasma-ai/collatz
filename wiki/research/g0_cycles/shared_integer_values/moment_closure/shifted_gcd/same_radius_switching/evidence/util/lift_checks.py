"""Exact lift identities, controls and quantitative constants.

No radius-six/seven context census is run. Output records finite first tests;
the explicit checks certify identities and controls, not uniform escape.
"""
from util.checks import require
import itertools
from fractions import Fraction
from math import gcd
from util.future_lifts import A, B, K, data, twoclass
C = K // 5

def v2(z):
    require(z > 0, 'exact obligation: z > 0')
    return (z & -z).bit_length() - 1

def forward(word, z, k=K):
    for x in word:
        require(v2(z) == 422 + x, 'exact obligation: v2(z) == 422 + x')
        z = 3 ** (266 + x) * (z >> 422 + x) + k
    return z

def pastclass(word, k=K):
    alpha, power = (k % A, 266)
    for x in word:
        mod = 3 ** power
        alpha = 3 ** (266 + x) * (alpha * pow(2, -422 - x, mod) % mod) + k
        power += 266 + x
        alpha %= 3 ** power
    return (alpha, power)

def native_beta(word, numerator, offset):
    power = word[-1] + 1
    beta = 1 << word[-1]
    for s in reversed(word[:-1]):
        beta = (beta - offset) * pow(numerator, -1, 1 << power) % (1 << power) << s
        power += s
    return (beta, power)

def native_control(z0, period, numerator, offset):
    word = period * 10
    rows = []
    for n in range(1, len(word) + 1):
        beta, e = native_beta(word[:n], numerator, offset)
        require(beta == z0 % (1 << e), 'exact obligation: beta == z0 % (1 << e)')
        z = beta
        for s in word[:n]:
            require(v2(z) == s, 'exact obligation: v2(z) == s')
            z = numerator * (z >> s) + offset
        rows.append(beta)
    require(rows[-1] == z0 and rows[-2] == z0, 'exact obligation: rows[-1] == z0 and rows[-2] == z0')
    return dict(start=z0, period=period, numerator=numerator, offset=offset, stabilized=True)

def check_all():
    result = {}
    require(3 ** 1330 > 2 ** 2108, 'exact obligation: 3 ** 1330 > 2 ** 2108')
    require(A * B < 2 ** 844, 'exact obligation: A * B < 2 ** 844')
    require(6 * A * B < 2 ** 847, 'exact obligation: 6 * A * B < 2 ** 847')
    theta = Fraction(211, 1500)
    kappa = 84399
    require(theta * 6000 == 844 and theta * 600000 == kappa + 1, 'exact obligation: theta * 6000 == 844 and theta * 600000 == kappa + 1')
    j = 1000
    require(1 << 422 * (j + 2) < 3 ** (266 + 267 * j), 'exact obligation: 1 << 422 * (j + 2) < 3 ** (266 + 267 * j)')
    result['constants'] = dict(c_lower='4218/5', qmin_upper=844, max_modulus_upper=847, OS_theta=str(theta), OS_kappa=kappa, bad_comparison_radius=j)
    consumer_theta = Fraction(703, 5000)
    require(6000 * consumer_theta == Fraction(4218, 5), 'exact obligation: 6000 * consumer_theta == Fraction(4218, 5)')
    require(600000 * consumer_theta == 84359 + 1, 'exact obligation: 600000 * consumer_theta == 84359 + 1')
    result['constants']['consumer_OS_theta'] = str(consumer_theta)
    result['constants']['consumer_OS_kappa'] = 84359
    require((B * K) ** 10 * 423 ** 133 < A ** 10 * 2 ** 3463, 'exact obligation: (B * K) ** 10 * 423 ** 133 < A ** 10 * 2 ** 3463')
    require(C < 2 ** 228, 'exact obligation: C < 2 ** 228')
    require(405 - 341 > 0, 'exact obligation: 405 - 341 > 0')
    result['denominator'] = dict(height_constant='3463/10', lower_exponent='408*m-113', sufficient_for_C5m=True)
    finite_denominators = 0
    for n in range(1, 13):
        for w in itertools.product((0, 1), repeat=n):
            p, q, s = data(w)
            if q > p:
                require(q - p > 1 << 408 * n - 113 > C * 5 ** n, 'exact obligation: q - p > 1 << 408 * n - 113 > C * 5 ** n')
                finite_denominators += 1
    result['denominator']['finite_word_checks'] = finite_denominators
    rows = []
    for n in range(1, 10):
        best = None
        for w in itertools.product((0, 1), repeat=n):
            beta, e = twoclass(w)
            y = forward(w, beta)
            p, _, _ = data(w)
            require(y % 2 == 0, 'exact obligation: y % 2 == 0')
            for x in (0, 1):
                be, ee = twoclass(w + (x,))
                require((be - beta) % (1 << e) == 0, 'exact obligation: (be - beta) % (1 << e) == 0')
                digit = be - beta >> e
                predicted = ((1 << 421 + x) - y // 2 * pow(p, -1, 1 << 422 + x)) % (1 << 422 + x)
                require(digit == predicted, 'exact obligation: digit == predicted')
                require((digit == 0) == (v2(y) == 422 + x), 'exact obligation: (digit == 0) == (v2(y) == 422 + x)')
                if best is None or digit < best[0]:
                    best = (digit, w + (x,))
        rows.append(dict(prefix_length=n, minimum_digit_bits=best[0].bit_length(), word=''.join(map(str, best[1]))))
    result['digit_recursion'] = rows
    physical = []
    N = 11839660693375499763094865902530833059878748532867040171455559530
    for n in range(1, 11):
        best = None
        for w in itertools.product((0, 1), repeat=n):
            beta, F = twoclass(w)
            m2 = 1 << F
            rho = beta + m2 * ((K - beta) * pow(m2, -1, A) % A)
            modulus = m2 * A
            rho += modulus * (-rho * pow(modulus, -1, 5) % 5)
            require(0 < rho < 5 * modulus and rho % 5 == 0 and ((rho - K) % A == 0), 'exact obligation: 0 < rho < 5 * modulus and rho % 5 == 0 and ((rho - K) % A == 0)')
            u, rem = divmod((rho >> 17) - N, 3 ** 82)
            require(rem == 0 and u > 0 and (u % 243 == 2) and (u % 5 == 0), 'exact obligation: rem == 0 and u > 0 and (u % 243 == 2) and (u % 5 == 0)')
            endpoint = forward(w, rho)
            require(endpoint % 5 == 0 and (endpoint - K) % A == 0, 'exact obligation: endpoint % 5 == 0 and (endpoint - K) % A == 0')
            if best is None or rho < best[0]:
                best = (rho, w)
        physical.append(dict(length=n, minimum_bits=best[0].bit_length(), word=''.join(map(str, best[1]))))
    result['physical_source_minima'] = physical
    comparisons = 0
    for j in range(4):
        c = j + 2
        for fext in itertools.product((0, 1), repeat=j + 1 + c):
            f = fext[:j + 1]
            beta, F = twoclass(f)
            be, FE = twoclass(fext)
            delta = be - beta >> F
            for past in itertools.product((0, 1), repeat=j):
                alpha, R = pastclass(past)
                t = (alpha - beta) * pow(2, -F, 3 ** R) % 3 ** R
                rho = beta + (t << F)
                modulus = (1 << F) * 3 ** R
                require(0 < rho < modulus, 'exact obligation: 0 < rho < modulus')
                extension = rho % (1 << FE) == be
                require(extension == ((t - delta) % (1 << FE - F) == 0), 'exact obligation: extension == ((t - delta) % (1 << FE - F) == 0)')
                require(1 << FE - F > 3 ** R, 'exact obligation: 1 << FE - F > 3 ** R')
                require(extension == (t == delta), 'exact obligation: extension == (t == delta)')
                comparisons += 1
    result['decoupling_comparisons'] = comparisons
    minima = []
    for j in range(5):
        n, c = (j + 1, j + 2)
        best = None
        for w in itertools.product((0, 1), repeat=n + c):
            beta, F = twoclass(w[:n])
            be, FE = twoclass(w)
            delta = be - beta >> F
            if best is None or delta < best[0]:
                best = (delta, w)
        cap = 3 ** (266 + 267 * j)
        require(best[0] > cap, 'exact obligation: best[0] > cap')
        minima.append(dict(radius=j, prefix=n, extension=c, min_delta_bits=best[0].bit_length(), max_ternary_bits=cap.bit_length(), word=''.join(map(str, best[1]))))
    result['future_only_first_test'] = minima
    p, q, s = data((0, 1))
    control01 = (q - p) // gcd(q - p, s)
    cycles = []
    for w, k in [((0,), B - A), ((0, 1), control01)]:
        p, q, s = data(w)
        z0 = k * s // (q - p)
        require(forward(w, z0, k) == z0, 'exact obligation: forward(w, z0, k) == z0')
        beta, e = twoclass(w * 6, k)
        require(beta == z0 and z0 < 1 << e, 'exact obligation: beta == z0 and z0 < 1 << e')
        be, ee = twoclass(w * 7, k)
        require(be == beta, 'exact obligation: be == beta')
        cycles.append(dict(word=''.join(map(str, w)), offset=str(k), source=str(z0), source_bits=z0.bit_length(), extension_digit=0))
    result['offset_controls'] = cycles
    result['native_controls'] = [native_control(14, (1, 2), 3, -1), native_control(66, (1, 1, 5), 5, 1), native_control(86, (1, 3, 3), 5, 1)]
    a, b, d = (209, 256, 29)
    p, q, s = data((0, 1), a, b)
    require(q - p == d and d < b - a, 'exact obligation: q - p == d and d < b - a')
    z = d * s // (q - p)
    require(z == 291584, 'exact obligation: z == 291584')
    y = a * (z // b) + d
    require(v2(z) == 8 and v2(y) == 9, 'exact obligation: v2(z) == 8 and v2(y) == 9')
    require(3 * a * (y // (2 * b)) + d == z, 'exact obligation: 3 * a * (y // (2 * b)) + d == z')
    result['generic_slope_control'] = dict(a=a, b=b, d=d, phase0=z, phase1=y, interval_caveat='a/b exceeds 4/5; not actual-three arithmetic')
    from util.contexts import System, star_check, rot
    actual = System(422, 156, K, 266)
    r0, m0 = actual.context((0,))
    r1, m1 = actual.context((0, 0, 0))
    lift, rem = divmod(r1 - r0, m0)
    require(rem == 0 and lift.bit_length() == 844 and (lift > 0), 'exact obligation: rem == 0 and lift.bit_length() == 844 and (lift > 0)')
    p, q, s = data((0, 1))
    D = q - p
    M = 2 * p * q
    carries = []
    for expected, val in enumerate((422, D.bit_length() - 2, D.bit_length() - 1)):
        kp = -(1 << val) * M * pow(s, -1, D) % D
        if kp % 2 == 0:
            kp += D
        sysp = System(422, 156, kp, 266)
        h, *_ = star_check(sysp, (1, 0, 1), 0, (0, 1), rot((0, 1), 1))
        require(h == expected, 'exact obligation: h == expected')
        carries.append(h)
    result['commissioned_controls'] = dict(coarse_lift_bits=lift.bit_length(), carries=carries)
    from util import source_census as sc
    terms, qs = sc.certified_convergent_denominators()
    zmin = 2 * (A * B) ** 8
    require(all((sc.period_contradiction(i, zmin, qs) for i in range(1, 3255))), 'exact obligation: all((sc.period_contradiction(i, zmin, qs) for i in range(1, 3255)))')
    require(not sc.period_contradiction(3255, zmin, qs), 'exact obligation: not sc.period_contradiction(3255, zmin, qs)')
    result['continued_fraction'] = dict(certified_terms=len(terms), max_partial_quotient=max(terms[1:]), period_exponent=3254, conditional_on_retained_census=True)
    return result
