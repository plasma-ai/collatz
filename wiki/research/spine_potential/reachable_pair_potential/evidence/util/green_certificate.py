"""Rational certificate: the 27/82 boundary exceeds the all-depth level-8 average.

Every rounded value is an upper bound with a common integer denominator.
This is a counterexample to unit-factor local averaging, not to a bound
with an arbitrary constant and not to qualitative coercivity.
"""
from fractions import Fraction as F
import json


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def ceildiv(a, b):
    return -(-a//b)


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def certificate():
    D = 10**12
    # Upper endpoints, certified by squaring integer numerators.
    s2, s6 = 1414213562374, 2449489742784
    require((s2-1)**2 < 2*D*D < s2*s2, 'sqrt(2) enclosure')
    require((s6-1)**2 < 6*D*D < s6*s6, 'sqrt(6) enclosure')
    a, b = ceildiv(s2, 4), ceildiv(3*s6, 4)
    q = F(s2+s6, 4*D)
    C = 1/(1-q)
    prev = [ceildiv(C.numerator*D, C.denominator)]
    J8_upper = None
    N = 40
    for k in range(1, 9):
        mod = 3**k
        rhs = [D+(ceildiv(b*prev[((2*r-1)//3) % (mod//3)], D)
                  if r % 3 == 2 else 0) for r in range(mod)]
        curr = [0]*mod
        for _ in range(N):
            curr = [rhs[r]+ceildiv(a*curr[(2*r) % mod], D) for r in range(mod)]
        # Exact positivity and Haar mass give max J_k <= 3^k C.
        tail = F(a, D)**N * mod*C
        tail_units = ceildiv(tail.numerator*D, tail.denominator)
        prev = [v+tail_units for v in curr]
        if k == 8:
            J8_upper = F(prev[4616], D)
    require(J8_upper < 2277, 'certified conditional average upper bound')

    clocks = []
    for y in (27, 82):
        x, c, seen = y, F(1), set()
        for _ in range(45):
            require(x not in seen, 'prefix must not repeat')
            seen.add(x)
            c *= F(3 if x % 2 else 1, 2)
            x = step(x)
        require(x == 4616, 'persistent pair endpoint')
        clocks.append(c)
        # The endpoint reaches the known cycle and is noncyclic.
        while x != 1:
            require(x not in seen, 'endpoint noncyclicity')
            seen.add(x)
            x = step(x)
    require(clocks[0] == F(3**33, 2**45) and clocks[1] == clocks[0]/3,
            'exact synchronous clocks')
    require(clocks[0]**3 > 1985**2, 'first irrational term lower bound')
    require(clocks[1]**3 > 382**2, 'second irrational term lower bound')
    require(1985+382 > 2277, 'strict witness margin')
    return {'endpoint': 4616, 'sources': [27, 82], 'time': 45,
            'odd_counts': [33, 32], 'Green_pair_strict_lower': 2367,
            'J8_certified_upper': str(J8_upper),
            'J8_upper_less_than': 2277,
            'finite_even_resolvent_terms': N,
            'remaining_even_tail_included': True}


if __name__ == '__main__':
    print(json.dumps(certificate(), indent=2))
