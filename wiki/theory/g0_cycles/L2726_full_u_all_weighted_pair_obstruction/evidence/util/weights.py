"""Complete smooth-weight exclusion for the two retained numerator lists.

The infinite bounds are the published premises specialized in the proof.
This module recomputes every finite remainder and logarithm enclosure.
"""

import gmpy2 as g

from intervals import PREC, dlog_three_two_power, dlog_two_three_power, ln, log2, require

SCALE = 10**80


def core(z):
    z = abs(g.mpz(z))
    if not z:
        return z
    z >>= g.bit_scan1(z)
    return g.remove(z, 3)[0]


def finite_axes(values, denominator):
    best = None
    for base, cap in ((2, 128), (3, 64)):
        for exponent in range(cap+1):
            if base == 3 and exponent == 0:
                continue
            scaled = [base**exponent*v for v in values]
            for u in values:
                for v in scaled:
                    for sign in (1, -1):
                        z = u-sign*v
                        if z:
                            value = core(z)
                            if best is None or value < best:
                                best = value
            require(best is not None and best >= denominator, 'finite axes have no strict cut')
    require(best == denominator, 'finite-axis norm minimum is one')


def log_interval(n):
    lo, hi = log2(int(n))
    return (g.mpz(lo.numerator*SCALE//lo.denominator),
            g.mpz(-((-hi.numerator*SCALE)//hi.denominator)))


def distance(lo, hi):
    require(lo <= hi, 'ordered logarithm enclosure')
    if lo//SCALE != hi//SCALE:
        return g.mpz(0)
    return min(lo % SCALE, SCALE-hi % SCALE)


def closest(values, c, d):
    i = j = 0
    best = None
    while i < len(values) and j < len(values):
        z = c*values[i]-d*values[j]
        if z and (best is None or abs(z) < best):
            best = abs(z)
        if z <= 0:
            i += 1
        else:
            j += 1
    return best


def check(values, denominator, spread, cutoff, label):
    values = list(map(g.mpz, values))
    denominator = g.mpz(denominator)
    require(min(values) > denominator, 'numerator minimum exceeds conductor')
    require(max(values) < 2**507, '507-bit numerator bound')
    require(max(values) < 2**spread*min(values) and spread <= 64, 'spread bound')
    require(all(v % 2 and v % 3 for v in values), 'prime-to-six representatives')
    require(len(set(values)) == len(values), 'distinct numerator representatives')
    require(3*ln(2)[0] > 2*PREC and ln(3)[0] > PREC and
            5*ln(3)[1] < 6*PREC, 'logarithm bounds for theorem constants')
    require(ln(10**12)[1] < 28*PREC and 10**12-1 > 600000*40**2,
            'Bugeaud-Laurent exponent ceiling')
    require(2**38*1024 < 10**15 and ln(2*10**20+65)[1] < 62*PREC and
            10**20-1 > 10**15*63, 'Matveev exponent ceiling')
    finite_axes(values, denominator)
    print(label, 'finite axes passed', flush=True)

    require(3**79 < 2**128 and 2**95 < 3**64, 'necessary tail valuations')
    order3, order2 = 2*3**79, 2**94
    require(min(order3, order2) > 10**12, 'residue periods exceed ceiling')
    logs3 = [dlog_two_three_power(int(v), 80) for v in values]
    logs2 = [dlog_three_two_power(int(v), 96) for v in values]
    for i, u in enumerate(values):
        for j, v in enumerate(values):
            if u == v:
                continue
            for sign in (1, -1):
                b = (logs3[i]-logs3[j]+(0 if sign == 1 else order3//2)) % order3
                require(not 129 <= b < 10**12, 'no residual pure-2 exponent')
                if logs2[i][0] == sign*logs2[j][0]:
                    c = (logs2[i][1]-logs2[j][1]) % order2
                    require(not 65 <= c < 10**12, 'no residual pure-3 exponent')

    ordered = sorted(values)
    for b in range(1, spread+1):
        for c in range(1, spread+1):
            value = closest(ordered, 1, g.mpz(2)**b*g.mpz(3)**c)
            require(value is not None and value >= denominator, 'same-sign exponent remainder')

    p, q = 3864812267597295609689840565, 2438425051595107335801557824
    l3, h3 = log_interval(3)
    err = max(abs(q*l3-p*SCALE), abs(q*h3-p*SCALE))
    logs = [log_interval(v) for v in values]
    eta = g.mpz(SCALE)
    for i in range(len(values)):
        for j in range(i+1, len(values)):
            lo = q*(logs[i][0]-logs[j][1])
            hi = q*(logs[i][1]-logs[j][0])
            eta = min(eta, distance(lo, hi)-10**20*err)
    require(eta > 0 and 3**cutoff*eta > 3*q*SCALE, 'strict inhomogeneous reduction margin')
    for c in range(1, cutoff):
        for b in range(1, 2*c+spread+2):
            value = closest(ordered, g.mpz(3)**c, g.mpz(2)**b)
            require(value is not None and value >= denominator, 'opposite-sign exponent remainder')
    print(label, 'all weights passed; mixed cutoff', cutoff, flush=True)
