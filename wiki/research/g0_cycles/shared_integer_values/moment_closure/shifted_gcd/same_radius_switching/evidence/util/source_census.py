"""Exact continuing-source census, period bound and minimum-height bound.

Map Phi(Z)=3^(v-156)Z/2^v+K with v=v2(Z) in {422,423}; letter x=v-422.
A radius-j window is a past p of j letters and a future f of j+1 letters.
Its class is Z mod 2^(1+sum_f s) (exact future valuations) and
Z mod 3^(266+sum_p r) (j predecessors and the step into the first).
The least positive residue rho continues when its orbit, after f, has one
more valuation in {422,423}.  No continuing rho at radius J puts every
phase of a cycle at or above 2(ab)^(J+1).
"""
import itertools
from fractions import Fraction

from mpmath import iv

from util.checks import require

A, B = 3**266, 2**422
K = 1551848006402113504948370330097145984603738386486617026684794267558205
CENSUS_RADIUS = 7
VERIFY_RADIUS = 5
CF_PRECISION = 24000
PERIOD_EXPONENT = 3254


def s_of(x):
    return 422 + x


def r_of(x):
    return 266 + x


def two_class(fut, k):
    """Return (Z mod 2^e, e) for Z following valuations of fut."""
    e = s_of(fut[-1]) + 1
    z = 1 << s_of(fut[-1])
    for x in reversed(fut[:-1]):
        m = 1 << e
        y = ((z - k) * pow(3, -r_of(x), m)) % m
        e += s_of(x)
        z = (y << s_of(x)) % (1 << e)
    return z, e


def three_class(past, k):
    """Return (Z mod 3^e, e) for Z reached through past."""
    e = 266
    z = k % 3**e
    for x in past:
        m = 3**e
        y = (z * pow(2, -s_of(x), m)) % m
        e += r_of(x)
        z = (3**r_of(x) * y + k) % 3**e
    return z, e


def census(j, k):
    """Count radius-j windows whose least source continues one letter."""
    pasts = {}
    for p in itertools.product((0, 1), repeat=j):
        alpha, e3 = three_class(p, k)
        pasts.setdefault(e3, []).append(alpha)
    futures = {}
    for f in itertools.product((0, 1), repeat=j + 1):
        beta, e2 = two_class(f, k)
        ext = [two_class(f + (x,), k) for x in (0, 1)]
        futures.setdefault(e2, []).append((beta, ext))
    windows = continuing = 0
    for e3, alphas in pasts.items():
        t3 = 3**e3
        for e2, entries in futures.items():
            inv = pow(2, -e2, t3)
            for alpha in alphas:
                for beta, ext in entries:
                    windows += 1
                    rho = beta + ((((alpha - beta) * inv) % t3) << e2)
                    require(rho > 0, 'least source is positive')
                    continuing += sum(rho % (1 << ee) == be for be, ee in ext)
    return windows, continuing


def verify_window_census(j, k):
    """Recompute by direct CRT, forward valuations and backward unwinding."""
    continuing = 0
    for p in itertools.product((0, 1), repeat=j):
        alpha, e3 = three_class(p, k)
        for f in itertools.product((0, 1), repeat=j + 1):
            beta, e2 = two_class(f, k)
            m2, m3 = 1 << e2, 3**e3
            rho = (beta * m3 * pow(m3, -1, m2) + alpha * m2 * pow(m2, -1, m3)) % (m2 * m3)
            z = rho
            for x in f:
                v = (z & -z).bit_length() - 1
                require(v == s_of(x), 'future valuation replay')
                z = 3**r_of(x) * (z >> v) + k
            continuing += ((z & -z).bit_length() - 1) in (422, 423)
            w = rho
            for x in reversed(p):
                require((w - k) % 3**r_of(x) == 0, 'past ternary replay')
                w = ((w - k) // 3**r_of(x)) << s_of(x)
            require((w - k) % 3**266 == 0, 'first predecessor step')
    return continuing


def word01_offset():
    from math import gcd
    p, q = 3**(266 + 267), 2**(422 + 423)
    s = 3**267 * 2**422 + 2**423 * 2**422
    return (q - p) // gcd(q - p, s)


def certified_convergent_denominators():
    iv.prec = CF_PRECISION
    theta = iv.log(3) / iv.log(2)

    def exact(raw):
        sign, man, exp, _ = raw
        value = Fraction(int(man) * 2**int(exp)) if exp >= 0 else Fraction(int(man), 2**(-int(exp)))
        return -value if sign else value

    lo, hi = exact(theta._mpi_[0]), exact(theta._mpi_[1])
    require(Fraction(79, 50) < lo < hi < Fraction(8, 5), 'log2(3) enclosure')

    def expansion(x, n):
        out = []
        for _ in range(n):
            q = x.numerator // x.denominator
            out.append(q)
            x -= q
            if x == 0:
                break
            x = 1 / x
        return out

    left, right = expansion(lo, 8000), expansion(hi, 8000)
    agree = 0
    while agree < min(len(left), len(right)) and left[agree] == right[agree]:
        agree += 1
    terms = left[:agree - 1]
    require(terms[:12] == [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2], 'known leading partial quotients')
    qs = [1, terms[1]]
    for a in terms[2:]:
        qs.append(a * qs[-1] + qs[-2])
    return terms, qs


def period_contradiction(mu, z_min, qs):
    """True when every cycle with m <= 2^mu contradicts Z_min >= z_min."""
    r_max = 267 * 2**mu
    idx = max(i for i, q in enumerate(qs) if q <= r_max)
    require(idx + 1 < len(qs), 'certified continued fraction covers the range')
    width = qs[idx] + qs[idx + 1]
    return z_min * Fraction(693147, 10**6) * A >= B * K * 2**mu * width


def least_lifetime_bits(length, k):
    return min(two_class(w, k)[0].bit_length()
               for w in itertools.product((0, 1), repeat=length))


def check_all():
    result = {}
    for j in range(CENSUS_RADIUS + 1):
        windows, continuing = census(j, K)
        require(windows == 2**(2 * j + 1) and continuing == 0, f'actual census radius {j}')
    for j in range(VERIFY_RADIUS + 1):
        require(verify_window_census(j, K) == 0, f'independent census radius {j}')
    ctrl_ba, ctrl_01 = B - A, word01_offset()
    for j in range(4):
        require(census(j, ctrl_ba)[1] == 1, f'b-a fixed-point control radius {j}')
        require(verify_window_census(j, ctrl_ba) == 1, f'b-a independent control radius {j}')
        require(census(j, ctrl_01)[1] == (0 if j == 0 else 2), f'word-01 control radius {j}')
    z_min = 2 * (A * B)**(CENSUS_RADIUS + 1)
    require(z_min.bit_length() - 1 == 6749, 'census minimum height')
    terms, qs = certified_convergent_denominators()
    require(all(period_contradiction(mu, z_min, qs) for mu in range(1, PERIOD_EXPONENT + 1)),
            'period contradiction through 2^3254')
    require(not period_contradiction(PERIOD_EXPONENT + 1, z_min, qs), 'period exponent is sharp for this method')
    require(PERIOD_EXPONENT > 3125, 'L11920 period hypothesis')
    require((B * K)**10 * 423**133 < A**10 * 2**3530, 'Rhin minimum-height constant')
    require(2**423 * A < B * 3**267, 'A-letter boundary ratio is the larger')
    lifetimes = [least_lifetime_bits(n, K) for n in range(1, 9)]
    require(lifetimes == [423, 845, 1266, 1687, 2108, 2526, 2950, 3371], 'least lifetime heights')
    require(least_lifetime_bits(6, ctrl_ba) == 423, 'lifetime control b-a')
    require(least_lifetime_bits(6, ctrl_01) == 846, 'lifetime control word 01')
    result.update(certified_terms=len(terms), max_partial_quotient=max(terms[1:]),
                  period_exponent=PERIOD_EXPONENT, census_radius=CENSUS_RADIUS,
                  least_lifetime_bits=lifetimes)
    return result
