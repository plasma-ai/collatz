"""Independent check of the constants of L13503 in rational interval arithmetic.

Route: every logarithm is enclosed by an exact rational interval built from the
series ln x = 2 artanh((x - 1)/(x + 1)) with an explicit tail bound, after
reducing x by a power of 2. Endpoints are Fractions rounded outward to a
2^-PREC grid. No floating point and no ball-arithmetic library is used. A
comparison is reported true only when it holds for every point of the
intervals. The program raises if any expected comparison fails.
"""

from fractions import Fraction as F
import math

PREC = 400  # grid 2^-PREC for outward rounding
TERMS = 150  # artanh terms; |y| <= 1/3 gives a tail below 2^-470


def down(x: F) -> F:
    return F(math.floor(x * 2**PREC), 2**PREC)


def up(x: F) -> F:
    return F(math.ceil(x * 2**PREC), 2**PREC)


class I:
    """Closed interval [lo, hi] with Fraction endpoints."""

    def __init__(self, lo, hi=None):
        lo = F(lo)
        hi = lo if hi is None else F(hi)
        assert lo <= hi
        self.lo, self.hi = lo, hi

    def __add__(self, o):
        o = o if isinstance(o, I) else I(o)
        return I(down(self.lo + o.lo), up(self.hi + o.hi))

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, o):
        o = o if isinstance(o, I) else I(o)
        return self + (-o)

    def __rsub__(self, o):
        return I(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, I) else I(o)
        ps = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return I(down(min(ps)), up(max(ps)))

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = o if isinstance(o, I) else I(o)
        assert o.lo > 0 or o.hi < 0, 'division by an interval containing 0'
        inv = I(down(1 / o.hi), up(1 / o.lo)) if o.lo > 0 else I(down(1 / o.hi), up(1 / o.lo))
        return self * inv

    def __rtruediv__(self, o):
        return I(o) / self

    def lt(self, c) -> bool:
        c = c if isinstance(c, I) else I(c)
        return self.hi < c.lo

    def gt(self, c) -> bool:
        c = c if isinstance(c, I) else I(c)
        return self.lo > c.hi

    def __repr__(self):
        return f'[{float(self.lo):.12f}, {float(self.hi):.12f}]'


def artanh_interval(y: F) -> I:
    """Enclose artanh(y) for rational |y| <= 1/3."""
    assert abs(y) <= F(1, 3)
    lo = hi = F(0)
    p = y
    y2 = y * y
    for j in range(TERMS):
        term = p / (2 * j + 1)
        lo += down(term)
        hi += up(term)
        p *= y2
    tail = abs(p) / ((2 * TERMS + 1) * (1 - y2))
    if y >= 0:
        hi += up(tail)
    else:
        lo -= up(tail)
    return I(lo, hi)


LN2 = artanh_interval(F(1, 3)) * 2  # ln 2 = 2 artanh(1/3)


def ln(x) -> I:
    """Enclose ln x for a positive rational x."""
    x = F(x)
    assert x > 0
    e = 0
    while x >= F(3, 2):
        x /= 2
        e += 1
    while x < F(3, 4):
        x *= 2
        e -= 1
    return LN2 * e + artanh_interval((x - 1) / (x + 1)) * 2


def log2(x) -> I:
    return ln(x) / LN2


def H2(x: F) -> I:
    """Binary entropy of a rational x in (0, 1/2]."""
    x = F(x)
    return -(I(x) * log2(x) + I(1 - x) * log2(1 - x))


failures = []


def check(name: str, ok: bool, detail: str = '') -> None:
    print(('  [ok] ' if ok else '  [FAIL] ') + name + (f'   {detail}' if detail else ''))
    if not ok:
        failures.append(name)


# sanity: ln 2 against a hand-known enclosure 0.693147180559945 < ln 2 < 0.693147180559946
check('ln 2 enclosure', LN2.gt(F('0.693147180559945')) and LN2.lt(F('0.693147180559946')), repr(LN2))

alpha = log2(3)
d = 2 - alpha
h = 1 - d * d
log2_6 = 1 + alpha
log2_15 = alpha + log2(5)
g = (1 - 2 * d) * log2_6 + d * log2_15
tau = F(7, 10) * alpha - 1
saving = 4 * h - g
eta_s = 19 * h / (20 * alpha)
eta_l = F(7, 10) * h - F(19, 20) * (tau / alpha) * saving

print('section 1 and 9 constants')
check('alpha in [1.58496, 1.58497)', alpha.gt(F('1.58496')) and alpha.lt(F('1.58497')), repr(alpha))
check('d in [0.41503, 0.41504)', d.gt(F('0.41503')) and d.lt(F('0.41504')), repr(d))
check('h in [0.82774, 0.82775)', h.gt(F('0.82774')) and h.lt(F('0.82775')), repr(h))
check('g in [2.06075, 2.06076)', g.gt(F('2.06075')) and g.lt(F('2.06076')), repr(g))
check('tau in [0.10947, 0.10948)', tau.gt(F('0.10947')) and tau.lt(F('0.10948')), repr(tau))
# h = (1 - 2d) + d alpha is an algebraic identity: (1 - 2d) + d (2 - d) = 1 - d^2
check('g = log2 6 - d log2(12/5) (both enclosures overlap)',
      not ((log2_6 - d * log2(F(12, 5))).lt(g.lo) or (log2_6 - d * log2(F(12, 5))).gt(g.hi)))
check('eta_s in [0.49613, 0.49614)', eta_s.gt(F('0.49613')) and eta_s.lt(F('0.49614')), repr(eta_s))
check('eta_l in [0.49738, 0.49739)', eta_l.gt(F('0.49738')) and eta_l.lt(F('0.49739')), repr(eta_l))

print('section 8 size conditions')
ratio = F(19, 20) * tau / (F(7, 10) * alpha)
check('lim r/k in (0.0937, 0.0938)', ratio.gt(F('0.0937')) and ratio.lt(F('0.0938')), repr(ratio))
check('1/4 + 4 lim r/k < 2/3', (F(1, 4) + 4 * ratio).lt(F(2, 3)), repr(F(1, 4) + 4 * ratio))
check('tau/20 - 0.00042 > 0.004', (tau / 20 - F(42, 10**5)).gt(F('0.004')), repr(tau / 20 - F(42, 10**5)))
check('(7/10) alpha - 19/20 < 0.16', (F(7, 10) * alpha - F(19, 20)).lt(F('0.16')))
check('(7/40) alpha > 0.2', (F(7, 40) * alpha).gt(F('0.2')))
check('1 + (7/10) log2 12 < 4', (1 + F(7, 10) * log2(12)).lt(4), repr(1 + F(7, 10) * log2(12)))
check('19/(20 alpha) < 7/10', (F(19, 20) / alpha).lt(F(7, 10)))
# Lemma 8.2: 8^(eps k) <= 2 X^0.00021 for eps <= 1e-4 and k <= 0.7 log2 X + 1:
# 8^(eps k) = 2^(3 eps k) <= 2^(0.00021 log2 X + 0.0003) and 2^0.0003 < 2.
check('3 * 10^(-4) * 7/10 = 0.00021 and 3 * 10^-4 < 1', F(3, 10**4) * F(7, 10) == F(21, 10**5))

print('section 12 clock window')
def exponent(kappa):
    return kappa * h - F(19, 20) * (kappa - 1 / alpha) * saving
def fits(kappa):
    return F(1, 4) + 4 * F(19, 20) * (1 - 1 / (alpha * kappa))
check('exponent > 1/2 at 0.6927', exponent(F('0.6927')).gt(F(1, 2)), repr(exponent(F('0.6927'))))
check('exponent < 1/2 at 0.6928', exponent(F('0.6928')).lt(F(1, 2)), repr(exponent(F('0.6928'))))
check('pieces fit at 0.708', fits(F('0.708')).lt(F(2, 3)), repr(fits(F('0.708'))))
check('pieces do not fit at 0.709', fits(F('0.709')).gt(F(2, 3)), repr(fits(F('0.709'))))

print('display (9.1)')
def sides(m: int, eps: F):
    mu = m * eps
    budget = F(24, 7)
    rho = 2 * log2(m + 1) / m + H2(eps) + I(budget + mu) * H2(mu / (budget + mu))
    kappa = F(3, m) + d * mu
    wide = 2 * d + log2(F(12, 5))
    return eta_s + F(7, 10) * (rho + d * kappa), eta_l + F(7, 10) * (rho + wide * kappa), rho, kappa

s1, s2, rho, kappa = sides(40000, F(1, 10**9))
print(f'    (40000, 1e-9): rho = {rho}, kappa = {kappa}')
check('(40000, 1e-9): first side < 0.499', s1.lt(F('0.499')), repr(s1))
check('(40000, 1e-9): second side < 0.499', s2.lt(F('0.499')), repr(s2))
s1, s2, rho, kappa = sides(40000, F(25, 10**10))
check('(40000, 2.5e-9): second side > 0.499', s2.gt(F('0.499')), repr(s2))
check('(40000, 2.5e-9): first side < 0.499', s1.lt(F('0.499')), repr(s1))
check('eps_0 = 1e-9 satisfies 0 < eps_0 <= 1e-4 and eps_0/16 < 1e-10',
      0 < F(1, 10**9) <= F(1, 10**4) and F(1, 10**9) / 16 < F(1, 10**10))

print('clause (c) constant')
# 4^0.998 < 4, so 4^0.998 / (3 ln 2) < 4 / (3 ln 2) < 2 iff ln 2 > 2/3
check('4 / (3 ln 2) < 2', (4 / (3 * LN2)).lt(2), repr(4 / (3 * LN2)))

print('section 12, the map 5x + 1')
check('log5 2 in (0.4306, 0.4307)', (LN2 / ln(5)).gt(F('0.4306')) and (LN2 / ln(5)).lt(F('0.4307')), repr(LN2 / ln(5)))

print('Lemma 3.2 at m = 8: gamma_8 and Z_8')
# ||j alpha|| for j <= 8, enclosed
gam = None
for j in range(1, 9):
    v = j * alpha
    n = math.floor(v.lo)
    assert math.floor(v.hi) == n
    frac = v - n
    dist_lo = min(frac.lo, 1 - frac.hi)
    gam = dist_lo if gam is None else min(gam, dist_lo)
print(f'    gamma_8 >= {float(gam):.6f}')
z8 = 52
check('Z_8 = 52 satisfies 8 / (3 * 52 ln 2) < gamma_8', (F(8) / (3 * z8 * LN2)).lt(gam))

print('FAILURES:', failures if failures else 'none')
raise SystemExit(1 if failures else 0)
