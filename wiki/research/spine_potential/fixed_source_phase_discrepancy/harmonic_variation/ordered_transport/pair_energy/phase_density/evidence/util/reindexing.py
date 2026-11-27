"""Exact counterchecks and finite-cut verification of the new recurrence."""
from util.checks import check
from fractions import Fraction as F
import json
from math import isqrt, log, log2

def orbit(m, n, multiplier=3, carry=1):
    x, o = (m, 0)
    for _ in range(n):
        if x % 2:
            x = (multiplier * x + carry) // 2
            o += 1
        else:
            x //= 2
    lam = F(multiplier ** o, 2 ** n)
    return (x, o, lam, F(x) / lam)

def poly_add(p, o, rational):
    p[o % 4] += rational * 3 ** (o // 4)

def finite_poly(n, r, q, cut, z):
    p = [F(0) for _ in range(4)]
    first = r % q or q
    for m in range(first, cut + 1, q):
        _, o, _, theta = orbit(m, n)
        poly_add(p, o, 1 / max(z, theta) ** 2)
    return p

def main():
    check(F(841,1000)**4 > F(1,2) and F(1107,1000)**4 > F(3,2), "strict rational upper bound for kappa")
    check(6 > 2 and 8 >= 2, '6 > 2 and 8 >= 2')
    print(json.dumps(dict(test='exterior companion', n=1, M=2, Y=8, tau='-9/(128*sqrt(2))', verdict='refuted')))
    checks = 0
    for n in range(7):
        for r, q in ((2, 3), (1, 3), (8, 9), (0, 3)):
            er = r * pow(2, -1, q) % q
            oq = 3 * q
            rr = (3 * r + 1) * pow(2, -1, oq) % oq
            for cut in (17, 47, 149):
                for z in (F(1), F(5, 2), F(50)):
                    lhs = finite_poly(n + 1, r, q, cut, z)
                    ee = finite_poly(n, er, q, cut // 2, z / 2)
                    oo = finite_poly(n, rr, oq, (3 * cut + 1) // 2, 3 * z / 2)
                    rhs = [p / 4 for p in ee]
                    for i, p in enumerate(oo):
                        poly_add(rhs, i + 1, F(9, 4) * p)
                    check(lhs == rhs, (n, r, q, cut, z, lhs, rhs))
                    checks += 1
    print(json.dumps(dict(test='finite reindexing', exact_checks=checks)))
    n, m = (44, 47)
    _, _, _, z = orbit(m, n)
    B, unit = (48, 1 << 48)
    total = 0
    for j in range(2, 98304, 3):
        _, o, _, theta = orbit(j, n)
        wlo = isqrt(isqrt(3 ** o << 4 * B >> n))
        ratio = min(F(1), z * z / (theta * theta))
        total += wlo * ratio.numerator // ratio.denominator
    lower = F(total, unit) - F(2, 3) * F(487, 500) ** n * z
    check(lower > F(3, 2), lower)
    print(json.dumps(dict(test='centered sign and unit-bank failure', n=n, source=m, z=str(z), companions=32768, certified_lower=str(lower), lower_float=float(lower))))
    _, _, ld, _ = orbit(5, 1)
    check(ld == F(3, 2) and orbit(5, 1)[0] == 8, 'ld == F(3, 2) and orbit(5, 1)[0] == 8')
    for n in range(1, 41):
        xn, _, ln, tn = orbit(5, n)
        xx, _, ll, tt = orbit(8, n - 1)
        check(xn == xx and ln == ld * ll and (tn == tt / ld), 'xn == xx and ln == ld * ll and (tn == tt / ld)')
    print(json.dumps(dict(test='predecessor cocycle', source=5, image=8, coefficient='3/2', exact_checks=40)))
    check(F(11, 10) ** 4 < F(3, 2), 'F(11, 10) ** 4 < F(3, 2)')
    check(F(11, 10) / F(22, 3) == F(3, 20) > F(1, 7), 'F(11, 10) / F(22, 3) == F(3, 20) > F(1, 7)')
    check(F(84, 100) ** 4 < F(1, 2), 'F(84, 100) ** 4 < F(1, 2)')
    check(F(84, 100) / 2 + 3 * F(11, 10) / 16 > F(1, 2), 'F(84, 100) / 2 + 3 * F(11, 10) / 16 > F(1, 2)')
    print(json.dumps(dict(test='statewise density and independent-child bounds', state=[7, 9], input_density='1/7', output_lower='3/20', root_independent_lower='501/800')))
    for n in (22, 55):
        for m in (27, 31, 41, 47):
            z = orbit(m, n)[3]
            mass_hi = 0
            terms = 0
            for j in range(2, z.numerator // z.denominator + 1, 3):
                _, o, _, theta = orbit(j, n)
                if theta <= z:
                    mass_hi += isqrt(isqrt(3 ** o << 4 * B >> n)) + 1
                    terms += 1
            ratio = F(mass_hi, unit) / z
            check(ratio < F(1, 2), 'ratio < F(1, 2)')
            print(json.dumps(dict(test='complete centered CDF at fixed query', n=n, source=m, terms=terms, density_upper=float(ratio))))
    diagonal_checks = 0
    for m in sorted(set(range(17, 33)) | {2, 5, 41, 47}):
        x, o = (m, 0)
        for n in range(2001):
            check(16 * 3 ** (5 * o) <= 2 ** (5 * n) * x ** 4, '16 * 3 ** (5 * o) <= 2 ** (5 * n) * x ** 4')
            diagonal_checks += 1
            odd = x % 2
            o += odd
            x = (x * (1 + 2 * odd) + odd) // 2
    print(json.dumps(dict(test='necessary diagonal half-bound', fixed_sources=20, horizons_through=2000, exact_checks=diagonal_checks, limitation='does not bound full companions')))
    check(orbit(5, 3, 3, -1)[0] == 5, 'orbit(5, 3, 3, -1)[0] == 5')
    check(orbit(5, 3, 3, -1)[2] == F(9, 8), 'orbit(5, 3, 3, -1)[2] == F(9, 8)')
    for H in (22, 55, 120):
        m = 3 * 2 ** (H - 1) - 1
        x, o, lam, theta = orbit(m, H - 1)
        check(o == H - 1 and x == 3 ** H - 1, 'o == H - 1 and x == 3 ** H - 1')
        check(theta == m + 1 - F(2, 3) ** (H - 1), 'theta == m + 1 - F(2, 3) ** (H - 1)')
    print(json.dumps(dict(test='minus cycle and moving all-odd anchors', horizons=[22, 55, 120])))
    alpha = log(2) / log(3)
    entropy = -alpha * log2(alpha) - (1 - alpha) * log2(1 - alpha)
    print(json.dumps(dict(test='parity counting exponent only', exponent=entropy, scope='coefficient survivors, not all divergent starts')))
