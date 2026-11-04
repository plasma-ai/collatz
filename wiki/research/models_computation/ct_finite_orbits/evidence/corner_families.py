"""Exact author checks for the rectangular four-CT normal form.

Run from the repository root with Python 3.11+ and its standard library:
    python3 wiki/research/models_computation/ct_finite_orbits/evidence/corner_families.py

This takes seconds and tests the claimed dictionary and finite-itinerary
example, not universality or eventual finiteness of the normalized-affine map.
Every check remains active under Python optimization.
"""

from collections import deque
from dataclasses import dataclass
from fractions import Fraction
from math import gcd


@dataclass(frozen=True)
class CT:
    a: int
    d: int
    b: int
    e: int

    def __post_init__(self):
        if not (0 <= self.a < self.d and 0 <= self.b < self.e):
            raise ValueError('noncanonical CT')
        if (self.a - self.b) % gcd(self.d, self.e) == 0:
            raise ValueError('overlapping CT support')

    def __call__(self, x):
        if (x - self.a) % self.d == 0:
            return self.b + self.e * ((x - self.a) // self.d)
        if (x - self.b) % self.e == 0:
            return self.a + self.d * ((x - self.b) // self.e)
        return x


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def divide_out(n, p):
    require(n != 0, 'valuation of zero')
    power = 0
    while n % p == 0:
        n //= p
        power += 1
    return n, power


def component(x, generators, limit):
    seen = {x}
    queue = deque([x])
    while queue:
        for generator in generators:
            y = generator(queue[0])
            if y not in seen:
                seen.add(y)
                queue.append(y)
                require(len(seen) <= limit, 'helper escaped predicted component')
        queue.popleft()
    return seen


def replace(n, p, q, r, s):
    n, a = divide_out(n, p)
    n, b = divide_out(n, r)
    return n * q**a * s**b


def corner_data(x, primes):
    p, q, r, s = primes
    u, a = divide_out(x, p)
    u, b = divide_out(u, q)
    u, c = divide_out(u, r)
    u, d = divide_out(u, s)
    return u, a + b, c + d


def check_finite_itineraries():
    """All-zero return words exist at every finite length, on exact APs."""
    checks = 0
    for k in range(25):
        period = 10 ** (k + 1)
        residue = pow(11, -1, period)
        for t in (-3, -1, 0, 2):
            x = residue + period * t
            original = x
            for _ in range(k):
                require(x % 10 == 1, 'return source is outside its progression')
                y = (21 * x - 1) // 10
                require(10 * y == 21 * x - 1, 'nonintegral affine step')
                require(y % 10 == 1, 'return target is outside its progression')
                require(replace(y, 2, 3, 5, 7) == y, 'unexpected prime replacement')
                require(
                    10 * (11 * y - 1) == 21 * (11 * x - 1), 'wrong conjugate update'
                )
                x = y
            require(
                10**k * (11 * x - 1) == 21**k * (11 * original - 1),
                'wrong exact iterate',
            )
            checks += 1
    # Check the converse on a full signed residue window for short words.
    for k in range(4):
        period = 10 ** (k + 1)
        for original in range(-period, period):
            x = original
            legal = x % 10 == 1
            for _ in range(k):
                if not legal:
                    break
                x = (21 * x - 1) // 10
                legal = x % 10 == 1
            require(
                legal == ((11 * original - 1) % period == 0),
                'finite itinerary and AP criterion disagree',
            )
            checks += 1
    return checks


def main():
    configurations = 0
    edge_checks = 0
    for primes in [(2, 3, 5, 7), (3, 5, 7, 11), (7, 2, 11, 3)]:
        p, q, r, s = primes
        helpers = (CT(0, 2, 1, 2), CT(0, 2 * p, 1, 2 * q), CT(0, 2 * r, 1, 2 * s))
        for u in [-23, -1, 1, 13, 23]:
            if gcd(u, p * q * r * s) != 1:
                continue
            for n in range(6):
                for m in range(6):
                    grid = {
                        u * p ** (n - i) * q**i * r ** (m - j) * s**j
                        for i in range(n + 1)
                        for j in range(m + 1)
                    }
                    lift = {2 * x + bit for x in grid for bit in (0, 1)}
                    actual = component(2 * min(grid), helpers, len(lift))
                    require(actual == lift, 'wrong full helper component')
                    source_corner = u * q**n * s**m
                    target_corner = u * p**n * r**m
                    require(
                        [x for x in grid if gcd(x, p * r) == 1] == [source_corner],
                        'nonunique source corner',
                    )
                    require(
                        [x for x in grid if gcd(x, q * s) == 1] == [target_corner],
                        'nonunique target corner',
                    )
                    require(
                        replace(target_corner, p, q, r, s) == source_corner,
                        'incorrect normalization',
                    )
                    configurations += 1
        require(component(0, helpers, 2) == {0, 1}, 'zero helper')

        for multiplier in [1, 2, 5]:
            d, e = multiplier * p * r, (multiplier + 1) * q * s
            for a, b in [(1, 1), (d - 1, e - 1)]:
                connector = CT(2 * a, 2 * d, 2 * b + 1, 2 * e)
                for t in range(-200, 201):
                    x, y = a + d * t, b + e * t
                    require(connector(2 * x) == 2 * y + 1, 'wrong connector image')
                    require(connector(2 * y + 1) == 2 * x, 'wrong connector inverse')
                    normalized = replace(y, p, q, r, s)
                    require(gcd(normalized, p * r) == 1, 'not in corner domain')
                    require(
                        replace(normalized, q, p, s, r) == y,
                        'prime replacement not invertible',
                    )
                    u, n, m = corner_data(y, primes)
                    require(normalized == u * q**n * s**m, 'wrong quotient target')
                    require(y == u * p**n * r**m, 'gate not at target corner')
                    if q > p and s > r and e > d:
                        lower = Fraction(e, d) * abs(x) - abs(
                            Fraction(b) - Fraction(e * a, d)
                        )
                        require(abs(normalized) >= lower, 'proper-growth inequality')
                    reflected_a, reflected_b = d - a, e - b
                    reflected_y = reflected_b + e * ((-x - reflected_a) // d)
                    require(reflected_y == -y, 'incorrect signed reflection')
                    edge_checks += 1
                require(
                    connector(0) == 0 and connector(1) == 1,
                    'connector touches the zero helper component',
                )
    y = (21 * 81 - 11) // 10
    require(y == 169 and replace(y, 2, 3, 5, 7) == 169, 'length-marker counterexample')
    itineraries = check_finite_itineraries()
    print(
        f'{configurations} exact helper components; {edge_checks} signed gate edges; '
        f'{itineraries} finite-itinerary checks'
    )


if __name__ == '__main__':
    main()
