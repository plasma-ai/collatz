"""Adjacent-radius compatibility, full residual gcds and exact escape constants."""
from .checks import require
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, log2
K = 1551848006402113504948370330097145984603738386486617026684794267558205
C = K // 5
A, B = (3 ** 266, 2 ** 422)

def close(w):
    p, q, s = (1, 1, 0)
    for x in w:
        aa, bb = (A * 3 ** x, B * 2 ** x)
        s, p, q = (aa * s + bb * q, aa * p, bb * q)
    return (p, q, s)

@lru_cache(None)
def context(w, j, d):
    return asymmetric(w[:j], w[j:], d)

@lru_cache(None)
def asymmetric(past, future, d):
    s = 422 + future[-1]
    r2, e2 = (1 << s, s + 1)
    for x in future[-2::-1]:
        s, r = (422 + x, 266 + x)
        r2 = (r2 - d) * pow(3, -r, 1 << e2) % (1 << e2) << s
        e2 += s
    e3, r3 = (266, d % A)
    for x in past:
        e3 += 266 + x
        mod = 3 ** e3
        r3 = (3 ** (266 + x) * r3 * pow(2, -(422 + x), mod) + d) % mod
    m2, m3 = (1 << e2, 3 ** e3)
    return (r2 + m2 * ((r3 - r2) * pow(m2, -1, m3) % m3), m2 * m3)

def at(w, i, j, d):
    return context(tuple((w[k % len(w)] for k in range(i - j, i + j + 1))), j, d)

def edge(w, i, j, d):
    z, mod = at(w, i, j, d)
    z1, mod1 = at(w, i + 1, j, d)
    x, left, right = (w[i % len(w)], w[(i - j) % len(w)], w[(i + j + 1) % len(w)])
    require(z % (B * 2 ** x) == 0, 'z % (B * 2 ** x) == 0')
    tz = A * 3 ** x * (z // (B * 2 ** x)) + d
    aa, bb = (A * 3 ** left, B * 2 ** right)
    cc, rem = divmod(bb * (tz - z1), mod1)
    require(rem == 0, 'rem == 0')
    return (aa, bb, cc)

def floor_sum(n, m, a, b):
    """Sum floor((a*i+b)/m), 0<=i<n; nonnegative inputs, Euclidean algorithm."""
    result = 0
    while True:
        aq, a = divmod(a, m)
        bq, b = divmod(b, m)
        result += aq * n * (n - 1) // 2 + bq * n
        top = a * n + b
        if top < m:
            return result
        n, b = divmod(top, m)
        a, m = (m, a)

def odd_hits(limit, residue, modulus, width):
    """Count odd d in [1,limit] with d*residue mod modulus < width."""
    n = (limit + 1) // 2
    a, b = (2 * residue, residue)
    return n - floor_sum(n, modulus, a, b + modulus - width) + floor_sum(n, modulus, a, b)

def check_all():
    out = {}
    small = 0
    for m in range(2, 30):
        for r in range(m):
            for width in range(1, m + 1):
                for limit in (1, 2, 7, 35):
                    require(odd_hits(limit, r, m, width) == sum((d * r % m < width for d in range(1, limit + 1, 2))), 'odd_hits(limit, r, m, width) == sum((d * r % m < width for d in range(1, limit + 1, 2)))')
                    small += 1
    out['floor_sum_bruteforce_checks'] = small
    require(3 ** 1330 > 2 ** 2108, '3 ** 1330 > 2 ** 2108')
    require((3 * A + K) ** 200 < (2 * B) ** 200 * 2 ** 37, '(3 * A + K) ** 200 < (2 * B) ** 200 * 2 ** 37')
    c, rate = (F(4218, 5), F(585, 74))
    require(c * rate == 6669, 'c * rate == 6669')
    x = 3125
    lower_k = F(x, 2) - F(3, 2) - 1 / c
    escape_margin = 669 * lower_k - rate * (353 + 15 * x) + rate - 3 - 600000
    require(escape_margin > 0, 'escape_margin > 0')
    require(F(669, 2) - 15 * rate > 0, 'F(669, 2) - 15 * rate > 0')
    out['safe_escape'] = {'rate': str(rate), 'radius_coefficient': 6669, 'margin_at_log2_m_3125': str(escape_margin), 'margin_decimal': float(escape_margin), 'increasing_slope': str(F(669, 2) - 15 * rate)}
    words = [tuple(map(int, text)) for text in ('01', '00101', '001011', '00011', '0011011', '01011010')]
    plaquettes = 0
    zero_plaquettes = 0
    closing_tests = 0
    controls = []
    for w in words:
        p, q, s = close(w)
        D = q - p
        require(D > 0, 'D > 0')
        d0 = D // gcd(D, s)
        for d in (C, K, d0):
            for j in range(4):
                for i in range(len(w)):
                    rho, mod = at(w, i, j, d)
                    fine, mfine = at(w, i, j + 1, d)
                    rn, mn = at(w, i + 1, j, d)
                    fn, mfn = at(w, i + 1, j + 1, d)
                    t, rem = divmod(fine - rho, mod)
                    tn, remn = divmod(fn - rn, mn)
                    require(rem == remn == 0, 'rem == remn == 0')
                    L = mfine // mod
                    require(0 <= t < L, '0 <= t < L')
                    aa, bb, cc = edge(w, i, j, d)
                    _, _, cf = edge(w, i, j + 1, d)
                    require(aa * bb * cf == cc + aa * t - bb * tn, 'aa * bb * cf == cc + aa * t - bb * tn')
                    plaquettes += 1
                    if cc == cf == t == tn == 0:
                        zero_plaquettes += 1
                    rot = w[i:] + w[:i]
                    pr, qr, sr = close(rot)
                    full, rem = divmod(d * sr - D * rho, mod)
                    ff, remf = divmod(d * sr - D * fine, mfine)
                    require(rem == remf == 0 and L * ff == full - D * t, 'rem == remf == 0 and L * ff == full - D * t')
                    require(gcd(D, full) == gcd(D, d * sr), 'gcd(D, full) == gcd(D, d * sr)')
                    require(gcd(D, ff) == gcd(D, d * sr), 'gcd(D, ff) == gcd(D, d * sr)')
                    rzero, mzero = at(w, 0, j, d)
                    ezero, remzero = divmod(d*s-D*rzero, mzero)
                    pp, qq, ss = close(w[:i])
                    require(remzero == 0, 'initial full closing residual')
                    require(qq*mfine*ff-pp*mzero*ezero == D*(pp*rzero+d*ss-qq*fine),
                            'non-nested prefix compatibility with full divisor')
                    closing_tests += 1
            if d == d0:
                j = len(w) - 1
                phase = F(d * s, D)
                require(phase.denominator == 1, 'phase.denominator == 1')
                zero = []
                for i in range(len(w)):
                    rr, mm = at(w, i, j, d)
                    require(phase == rr and 5 * rr < mm, 'phase == rr and 5 * rr < mm')
                    require(edge(w, i, j, d)[2] == 0, 'edge(w, i, j, d)[2] == 0')
                    zero.append(int(phase).bit_length())
                    xx = w[i]
                    phase = A * 3 ** xx * phase / (B * 2 ** xx) + d
                require(phase == F(d * s, D), 'phase == F(d * s, D)')
                controls.append({'word': ''.join(map(str, w)), 'd_bits': d.bit_length(), 'ordinary_phase_bits': zero, 'radius': j, 'lowest_fifth': True})
    out['plaquettes'] = {'checked': plaquettes, 'all_zero': zero_plaquettes, 'full_gcd_and_nested_checks': closing_tests, 'changed_offset_cycles': controls}
    rr, mm = at((0, 0, 1), 0, 3, C)
    z = rr + mm
    require(z > F(2 ** 3375, 5), 'z > F(2 ** 3375, 5)')
    require((z & -z).bit_length() - 1 == 422, '(z & -z).bit_length() - 1 == 422')
    H = 156
    native_shifted = (2 ** H - 1) * z // 2 ** H
    require(native_shifted % 2 ** 266 == 0 and native_shifted % 2 ** 267 != 0, 'native_shifted % 2 ** 266 == 0 and native_shifted % 2 ** 267 != 0')
    pure_at_r = F(3 ** 266 * native_shifted, 2 ** 266)
    pure_at_r1 = pure_at_r * F(3, 2)
    require(pure_at_r.denominator == 1 and pure_at_r1.denominator == 2, 'pure_at_r.denominator == 1 and pure_at_r1.denominator == 2')
    real_next = A * (z // B) + C
    actual_next_shifted = F((2 ** H - 1) * real_next, 2 ** H)
    require(actual_next_shifted != pure_at_r, 'actual_next_shifted != pure_at_r')
    require(actual_next_shifted == pure_at_r / 2 ** H + F((2 ** H - 1) * C, 2 ** H), 'actual_next_shifted == pure_at_r / 2 ** H + F((2 ** H - 1) * C, 2 ** H)')
    out['fixed_ratio_bridge'] = {'source_bits': z.bit_length(), 'pure_ratio_integer_steps': 266, 'next_pure_fraction': str(pure_at_r1 % 1), 'reset_identity': True, 'additive_ratio_log2': log2(C) - log2(z) - log2(F(A, B))}
    require(small == 34216, 'complete floor-sum grid')
    require(plaquettes == closing_tests == 396 and zero_plaquettes == 47, 'complete compatibility grid')
    require(escape_margin == F(49882508, 703), 'exact escape margin')
    for j in range(6):
        eligible = edges = 0
        for w in product((0, 1), repeat=2*j+2):
            z, _ = context(w[:-1], j, C)
            zn, mn = context(w[1:], j, C)
            x = w[j]
            tz = A*3**x*(z//(B*2**x))+C
            bb = B*2**w[-1]
            cc, rem = divmod(bb*(tz-zn), mn)
            require(rem == 0, 'full adjacent intercept is integral')
            eligible += cc % bb == 0
            edges += 1
        require(edges == 2**(2*j+2) and eligible == 0,
                'finite all-edge histogram has no reachable zero source')
    return out
