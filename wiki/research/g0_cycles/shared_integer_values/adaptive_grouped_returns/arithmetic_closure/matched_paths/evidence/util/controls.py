"""Direct lattice enumeration and literal signed/changed-forcing cycles."""
import random
import itertools
from math import gcd, lcm
from .sources import need
from .images import restrict


def in_lattice(x, y, state):
    base, (a, b, c, d) = state
    xx, yy = x-base[0], y-base[1]
    det = a*d-b*c
    return (d*xx-b*yy) % det == 0 and (a*yy-c*xx) % det == 0


def lattice_enumeration():
    rng = random.Random(2484)
    examined = 0
    for _ in range(200):
        constraints = [(rng.randrange(-9, 10), rng.randrange(-9, 10),
                        rng.randrange(-9, 10), rng.randrange(1, 7)) for _ in range(3)]
        state = ((0, 0), (1, 0, 0, 1))
        for u, v, rhs, mod in constraints:
            state = restrict(*state, u, v, rhs, mod)
            if state is None:
                break
        period = lcm(*(c[3] for c in constraints))
        for x, y in itertools.product(range(period), repeat=2):
            expected = all((u*x+v*y-rhs) % mod == 0 for u, v, rhs, mod in constraints)
            actual = state is not None and in_lattice(x, y, state)
            need(expected == actual, 'independent exhaustive congruence solution census')
            examined += 1
    return examined


def native(start, multiplier, forcing):
    x, values, exps = start, [], []
    while not values or x != start:
        need(x > 0 and x % 2 and x not in values, 'native primitive cycle')
        values.append(x)
        y, exponent = multiplier*x+forcing, 0
        while y % 2 == 0:
            exponent += 1
            y //= 2
        need(exponent > 0, 'native positive exponent')
        exps.append(exponent)
        x = y
    count = len(values)
    h = {}
    for i in range(count):
        p, two, constant = 1, 1, 0
        for length in range(1, count):
            constant = multiplier*constant+forcing*two
            p *= multiplier
            two <<= exps[(i+length-1) % count]
            j = (i+length) % count
            g = gcd(constant, two-p)
            need(g % 2 and (values[j]-values[i]) % g == 0, 'native content divides actual distance')
            h[i, j] = (values[j]-values[i])//g
            need(h[i, j] % 2 == 0, 'native parity consumer')
    partitions = 0
    for cuts in itertools.combinations(range(count), 4):
        total = sum(h[u, v] for u, v in zip(cuts, cuts[1:]+cuts[:1]))
        need(total % 4 == 0, 'native cyclic partition consumer')
        partitions += 1
    return dict(multiplier=multiplier, forcing=forcing, values=values,
                exponents=exps, proper_segments=len(h), four_cut_partitions=partitions)
