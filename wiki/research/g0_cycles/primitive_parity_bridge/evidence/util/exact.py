"""Exact quadratic arithmetic and literal cycle coordinates for fixed evidence."""

from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd

from tools import Checker


CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


def free(n, primes=(2, 3)):
    n = abs(n)
    if not n:
        return 0
    for p in primes:
        while n % p == 0:
            n //= p
    return n


def smooth_norm(value, primes=(2, 3)):
    return F(free(value.numerator, primes), free(value.denominator, primes))


@dataclass(frozen=True)
class Quad:
    a: F
    b: F
    d: int

    def __post_init__(self):
        object.__setattr__(self, 'a', F(self.a))
        object.__setattr__(self, 'b', F(self.b))

    def cast(self, value):
        if isinstance(value, Quad):
            if value.d != self.d:
                raise ValueError('incompatible quadratic fields')
            return value
        return Quad(value, 0, self.d)

    def __add__(self, other):
        other = self.cast(other)
        return Quad(self.a + other.a, self.b + other.b, self.d)

    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.a, -self.b, self.d)

    def __sub__(self, other):
        return self + -self.cast(other)

    def __rsub__(self, other):
        return self.cast(other) + -self

    def __mul__(self, other):
        other = self.cast(other)
        return Quad(self.a * other.a + self.d * self.b * other.b,
                    self.a * other.b + self.b * other.a, self.d)

    __rmul__ = __mul__

    def conj(self):
        return Quad(self.a, -self.b, self.d)

    def norm(self):
        return self.a * self.a - self.d * self.b * self.b

    def inv(self):
        n = self.norm()
        return Quad(self.a / n, -self.b / n, self.d)

    def __truediv__(self, other):
        return self * self.cast(other).inv()

    def sign(self):
        if not self.b:
            return (self.a > 0) - (self.a < 0)
        if not self.a or self.a * self.b > 0:
            return (self.b > 0) - (self.b < 0)
        n = self.norm()
        return ((n > 0) - (n < 0)) * ((self.a > 0) - (self.a < 0))


def radical_power(d, exponent):
    require(exponent >= 0, 'nonnegative coefficient exponent')
    return Quad(0, d ** (exponent // 2), d) if exponent % 2 else Quad(d ** (exponent // 2), 0, d)


def numerator(word, m=3):
    prefix, result = 0, 0
    for j, e in enumerate(word):
        result += m ** (len(word) - 1 - j) * 2 ** prefix
        prefix += e
    return result


def cycle(word, m=3, b=1):
    word = tuple(word)
    require(bool(word) and all(isinstance(e, int) and e >= 1 for e in word), 'positive word')
    k, total = len(word), sum(word)
    delta = 2 ** total - m ** k
    require(delta != 0, 'nonzero full determinant')
    xs = [F(b * numerator(word[j:] + word[:j], m), delta) for j in range(k)]
    for j, e in enumerate(word):
        require(m * xs[j] + b == 2 ** e * xs[(j+1) % k], 'literal odd-step recurrence')
        require(xs[j].numerator % 2 != 0 and gcd(xs[j].denominator, 2*m) == 1,
                'exact odd valuation and good denominator')
    require(len({x.denominator for x in xs}) == 1, 'common reduced source denominator')
    return k, total, delta, xs


def coordinate(word, m=3, b=1):
    k, total, delta, xs = cycle(word, m, b)
    require(k % 2 != 0 or total % 2 != 0, 'omitted parity domain')
    clock = 'K' if k % 2 == 0 else 'A' if total % 2 == 0 else 'F'
    ticks = []
    for e in word:
        if clock == 'K':
            ticks.append((1, e))
        elif clock == 'A':
            ticks.extend([(1, 1)] + [(0, 1)] * (e-1))
        else:
            ticks.extend([(1, 0)] + [(0, 1)] * e)
    length, r = len(ticks), len(ticks) // 2
    d = 2 ** (total % 2) * m ** (k % 2)
    z = [xs[0]]
    for mu, de in ticks:
        z.append((m ** mu * z[-1] + b * mu) / 2 ** de)
    require(z.pop() == z[0], 'full clock closes')
    aa, bb, ss, heights = [], [], [], []
    for j in range(length):
        window = [ticks[(j+i) % length] for i in range(r)]
        h = 2 * sum(x[0] for x in window) - k
        g = 2 * sum(x[1] for x in window) - total
        height = -g if clock == 'K' else h
        a = radical_power(d, max(height, 0))
        other = radical_power(d, max(-height, 0))
        aa.append(a)
        bb.append(other)
        ss.append(a * z[j] + other * z[(j+r) % length])
        heights.append(height)
    lam, forcing = [], []
    for j in range(length):
        n = (j+1) % length
        p = (j+r) % length
        mu, de = ticks[j]
        mu2, de2 = ticks[p]
        lhs = aa[n] * F(m ** mu, 2 ** de) / aa[j]
        rhs = bb[n] * F(m ** mu2, 2 ** de2) / bb[j]
        q = aa[n] * F(b * mu, 2 ** de) + bb[n] * F(b * mu2, 2 ** de2)
        require(lhs == rhs and ss[n] == lhs * ss[j] + q, 'common multiplier and full forcing')
        require(ss[p] == ss[j], 'half periodicity')
        diff = aa[j] * z[j] - bb[j] * z[p]
        require(ss[j].conj() in (diff, -diff), 'Galois difference retains both states')
        lam.append(lhs)
        forcing.append(q)
    mult = Quad(1, 0, d)
    for v in lam[:r]:
        mult *= v
    expected = Quad(0, F(m ** (k//2), 2 ** ((total+1)//2)), d)
    require(mult == expected and (1-mult).norm() == F(delta, 2 ** total), 'half multiplier and determinant')
    theta = Quad(2 ** ((total+1)//2), -m ** (k//2), d)
    require(theta.norm() == 2 ** (total % 2) * delta, 'full quadratic conductor')
    for s in ss:
        bs = theta * s
        require(free(bs.a.denominator, (2, m)) == free(bs.b.denominator, (2, m)) == 1,
                'full forcing numerator localized at bad primes only')
        require((free(s.a.denominator, (2, m)) == free(s.b.denominator, (2, m)) == 1)
                == (xs[0].denominator == 1), 'coordinate integrality iff ordinary source')
        if m == 3 and b == 1 and xs[0] > 0:
            tau = (1-mult) / (1+mult)
            signed = s.conj() if s.conj().sign() >= 0 else -s.conj()
            require((tau*s-signed).sign() >= 0, 'exact positive-source thin strip')
    return dict(k=k, total=total, delta=delta, xs=xs, clock=clock, d=d,
                z=z, ticks=ticks, r=r, S=ss[:r], height=heights,
                multiplier=mult, theta=theta, lam=lam, forcing=forcing)


def unit6(value):
    n = value.norm()
    return bool(n and free(value.a.denominator) == free(value.b.denominator) == 1
                and free(n.numerator) == free(n.denominator) == 1)


def minimum_bound(q, k):
    a0 = (3 ** k).bit_length()

    def allowed(n):
        return (3*n+q) ** k >= 2 ** a0 * n ** k

    low, high = 0, 1
    while allowed(high):
        low, high = high, 2*high
    while high-low > 1:
        mid = (low+high)//2
        if allowed(mid):
            low = mid
        else:
            high = mid
    require(allowed(low) and not allowed(low+1), 'exact monotone minimum bound')
    return low


def smaller_targets(q, k):
    bounds = [minimum_bound(q, j) for j in range(1, k)]
    found = {}
    for seed in range(1, max(bounds)+1, 2):
        phases, exponents = [], []
        x = seed
        for _ in range(k-1):
            if x in phases:
                break
            phases.append(x)
            y = 3*x+q
            e = (y & -y).bit_length()-1
            exponents.append(e)
            x = y // 2 ** e
            if x == seed:
                if min(phases) == seed and seed >= 3*q:
                    found[tuple(phases)] = tuple(exponents)
                break
    return bounds, found
