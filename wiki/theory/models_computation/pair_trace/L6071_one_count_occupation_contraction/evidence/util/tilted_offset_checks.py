"""Exact Q(sqrt(2)) tests of count-indexed, all-length offset transfer."""
from fractions import Fraction as F
from itertools import product

class Q:

    def __init__(self, a=0, b=0):
        self.a, self.b = (F(a), F(b))

    def __add__(self, y):
        if not isinstance(y, Q):
            y = Q(y)
        return Q(self.a + y.a, self.b + y.b)
    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, y):
        return self + -y if isinstance(y, Q) else self + Q(-y)

    def __mul__(self, y):
        if not isinstance(y, Q):
            y = Q(y)
        return Q(self.a * y.a + 2 * self.b * y.b, self.a * y.b + self.b * y.a)
    __rmul__ = __mul__

    def inv(self):
        d = self.a * self.a - 2 * self.b * self.b
        return Q(self.a / d, -self.b / d)

    def __truediv__(self, y):
        return self * (y if isinstance(y, Q) else Q(y)).inv()

    def __pow__(self, n):
        ans = Q(1)
        x = self
        while n:
            if n & 1:
                ans = ans * x
            x = x * x
            n //= 2
        return ans

    def sign(self):
        if self.a == 0:
            return (self.b > 0) - (self.b < 0)
        if self.b == 0:
            return (self.a > 0) - (self.a < 0)
        if self.a * self.b > 0:
            return (self.a > 0) - (self.a < 0)
        d = self.a * self.a - 2 * self.b * self.b
        return ((d > 0) - (d < 0)) * ((self.a > 0) - (self.a < 0))

    def serial(self):
        return [str(self.a), str(self.b)]

    def approx(self):
        return float(self.a) + float(self.b) * 2 ** 0.5

def advance(mu, P, z):
    mod = 3 ** P
    period = 2 * 3 ** (P - 1)
    need(pow(2, period, mod) == 1, 'exact period for the all-length geometric sum')
    weight = (Q(1) - z) / (Q(1) - z ** period)
    out = [Q() for _ in range(mod)]
    inv = pow(2, -1, mod)
    power = inv
    for e in range(period):
        for r, mass in enumerate(mu):
            if mass.sign():
                q = (3 * r + 1) * power % mod
                out[q] = out[q] + weight * mass
        weight = weight * z
        power = power * inv % mod
    need((sum(out, Q()) - Q(1)).sign() == 0, '(sum(out, Q()) - Q(1)).sign() == 0')
    need(all((x.sign() >= 0 for x in out)), 'all((x.sign() >= 0 for x in out))')
    return out

def main():
    z = Q(0, F(1, 4))
    rho2 = Q(27) / Q(-1, 2) ** 2
    distributions = [[Q(1)]]
    for P in range(1, 6):
        distributions.append(advance(distributions[-1], P, z))
    for P in range(1, 4):
        partial = [Q() for _ in range(3 ** P)]
        for gaps in product(range(5), repeat=P):
            C = 0
            length = 0
            for gap in gaps:
                C = 3 * C + (1 << length)
                length += 1 + gap
            q = C * pow(1 << length, -1, 3 ** P) % 3 ** P
            partial[q] = partial[q] + (Q(1) - z) ** P * z ** sum(gaps)
        need(all(((a - b).sign() >= 0 for a, b in zip(distributions[P], partial))), 'all(((a - b).sign() >= 0 for a, b in zip(distributions[P], partial)))')
        need((sum(partial, Q()) - (Q(1) - z ** 5) ** P).sign() == 0, '(sum(partial, Q()) - (Q(1) - z ** 5) ** P).sign() == 0')
    witnesses = []
    maxima = []
    for P in range(1, 5):
        before = Q()
        after = Q()
        best = (0, None)
        for B in range(1, 3 ** P):
            before = before + distributions[P][B]
            after = after + distributions[P + 1][B]
            difference = rho2 * after ** 2 - before ** 2
            ratio = rho2.approx() ** 0.5 * after.approx() / before.approx()
            if ratio > best[0]:
                best = (ratio, B)
            if difference.sign() > 0 and (len(witnesses) < 5 or (P == 3 and B == 10)):
                witnesses.append(dict(P=P, B=B, probability_before=before.serial(), probability_after=after.serial(), ratio_approx=ratio, square_difference=difference.serial()))
        maxima.append(dict(P=P, B=best[1], max_ratio_approx=best[0]))
    need(witnesses[0]['P'] == 3 and witnesses[0]['B'] == 5, "witnesses[0]['P'] == 3 and witnesses[0]['B'] == 5")
    result = dict(normalized_distributions_through=5, deep_one_count_witnesses=witnesses, finite_maxima=maxima, independent_gap_products_checked=155)
    return result


def need(ok, message):
    if not ok:
        raise AssertionError(message)
