"""Variable-depth excursion heads, coupled tails, incoming reconstruction and exponent lifting.

All checks use optimization-immune obligations; no cached output is read.
"""

from util.obligations import require

import json
from collections import Counter
from util.heads import O, core, valuation
from util.record_checks import norm, plus
from util.literal import walk

def v2(n):
    require(n > 0, 'excursions: n > 0')
    return (n & -n).bit_length() - 1

def address(n):
    t = n + 1
    k = v2(t)
    s, u = valuation(t >> k, 3)
    require(k >= 1, 'excursions: k >= 1')
    return (k + s, u)

def height(x):
    return (1 << x[0]) * x[1]

def fast_q(x):
    if x == O:
        return O
    z = 3 ** x[0] * x[1] - 1
    return address(z >> v2(z))

def parameters(x):
    require(x != O and core(x), 'excursions: x != O and core(x)')
    t = height(x)
    d, u = valuation(t - 2, 3)
    if not d:
        return None
    require(u % 2 == 0 and u % 3, 'excursions: u % 2 == 0 and u % 3')
    s, odd_unit = valuation(1 + (1 << 2 * d - 1) * u, 3)
    return (d, s, u, odd_unit)

def reset(x):
    d, s, u, odd_unit = parameters(x)
    require(s >= d >= 1, 'excursions: s >= d >= 1')
    p = (1 + s, odd_unit)
    require(core(p), 'excursions: core(p)')
    y = height(p) - 1
    virtual = 1 + (1 << 2 * d) * u
    require(address(virtual) == p, 'excursions: address(virtual) == p')
    require(walk(virtual, '10' * d) == height(x) - 1, "excursions: walk(virtual, '10' * d) == height(x) - 1")
    require(walk(y, '1' * (s + 1) + '0' + '10' * (d - 1)) == height(x) - 1, "excursions: walk(y, '1' * (s + 1) + '0' + '10' * (d - 1)) == height(x) - 1")
    y_d = (1 << d) * (virtual + 1) // 3 ** d - 1
    require(walk(y_d, '1' * (d + 1) + '0' + '10' * (d - 1)) == height(x) - 1, "excursions: walk(y_d, '1' * (d + 1) + '0' + '10' * (d - 1)) == height(x) - 1")
    require(address(y_d) == p, 'excursions: address(y_d) == p')
    require(9 ** d * height(p) < 8 ** d * height(x), 'excursions: 9 ** d * height(p) < 8 ** d * height(x)')
    z, local = (p, Counter())
    for _ in range(d):
        require(z != O, 'excursions: z != O')
        local[z] -= 1
        z = fast_q(z)
    require(z == x and norm(local) == d, 'excursions: z == x and norm(local) == d')
    image = Counter()
    for z, a in local.items():
        to = fast_q(z)
        if to != O:
            image[to] += a
    require(plus(local, image, -1) == Counter({x: 1, p: -1}), 'excursions: plus(local, image, -1) == Counter({x: 1, p: -1})')
    return (p, local)

def incoming(p):
    h, v = p
    if h < 2 or not core(p):
        return None
    n = 3 ** (h - 1) * v - 1
    e = v2(n)
    if e % 2 or not e:
        return None
    d = e // 2
    if d > h - 1:
        return None
    u = n // (1 << 2 * d - 1)
    t = 2 + 3 ** d * u
    j = v2(t)
    x = (j, t >> j)
    if not core(x):
        return None
    require(parameters(x)[:2] == (d, h - 1), 'excursions: parameters(x)[:2] == (d, h - 1)')
    require(reset(x)[0] == p, 'excursions: reset(x)[0] == p')
    return x

def lift_exponent(d, s):
    """Return an exact residue representative with these two valuations."""
    require(s >= 1 and d >= 1, 'excursions: s >= 1 and d >= 1')

    def f(m, precision):
        modulus = 3 ** (d + precision)
        a = (pow(4, 3 ** (d - 1) * m, modulus) - 1) % modulus
        require(a % 3 ** d == 0, 'excursions: a % 3 ** d == 0')
        return (1 + pow(4, d, 3 ** precision) * (a // 3 ** d)) % 3 ** precision
    m = 0
    for precision in range(1, s + 1):
        solutions = [m + digit * 3 ** (precision - 1) for digit in range(3) if f(m + digit * 3 ** (precision - 1), precision) == 0]
        require(len(solutions) == 1, 'excursions: len(solutions) == 1')
        m = solutions[0]
    if f(m, s + 1) == 0:
        m += 3 ** s
    require(m % 3 == 2 and f(m, s) == 0 and (f(m, s + 1) != 0), 'excursions: m % 3 == 2 and f(m, s) == 0 and (f(m, s + 1) != 0)')
    r = 1 + 2 * 3 ** (d - 1) * m
    modulus = 3 ** (d + s + 1)
    t_mod = pow(2, r, modulus)
    require((t_mod - 2) % 3 ** d == 0 and (t_mod - 2) % 3 ** (d + 1) != 0, 'excursions: (t_mod - 2) % 3 ** d == 0 and (t_mod - 2) % 3 ** (d + 1) != 0')
    u_mod = (t_mod - 2) % modulus // 3 ** d
    value = (2 + pow(4, d, 3 ** (s + 1)) * u_mod) % 3 ** (s + 1)
    require(value % 3 ** s == 0 and value != 0, 'excursions: value % 3 ** s == 0 and value != 0')
    return (r, m)

def main():
    tails = []
    for d in range(1, 13):
        for extra in range(7):
            s = d + extra
            modulus = 3 ** (s + 1)
            u0 = (3 ** s - 2) * pow(pow(4, d, modulus), -1, modulus) % modulus
            residue = 10 * pow(pow(3, d, 16), -1, 16) % 16
            u = u0 + modulus * ((residue - u0) * pow(modulus, -1, 16) % 16)
            t = 2 + 3 ** d * u
            x = (2, t // 4)
            require(parameters(x)[:2] == (d, s), 'excursions: parameters(x)[:2] == (d, s)')
            p, local = reset(x)
            require(incoming(p) == x, 'excursions: incoming(p) == x')
            tails.append({'d': d, 's': s, 'source': x, 'target': p, 'correction_norm': norm(local)})
    exponents = []
    for d in range(1, 21):
        r, m = lift_exponent(d, d)
        row = {'d': d, 's': d, 'r': r, 'm': m, 'period': 2 * 3 ** (2 * d - 1), 'literal_replayed': d <= 6}
        if d <= 6:
            x = (r, 1)
            require(parameters(x)[:2] == (d, d), 'excursions: parameters(x)[:2] == (d, d)')
            p, _ = reset(x)
            require(incoming(p) == x, 'excursions: incoming(p) == x')
            row['target_j'] = p[0]
            row['target_unit_bitlength'] = p[1].bit_length()
        exponents.append(row)
    failures = []
    for d in range(1, 31):
        r = 1 + 2 * 3 ** (d - 1)
        modulus = 3 ** (d + 1)
        u_mod = (pow(2, r, modulus) - 2) % modulus // 3 ** d
        require(u_mod % 3 == 2, 'excursions: u_mod % 3 == 2')
        require((2 + pow(4, d, 3) * u_mod) % 3 == 1, 'excursions: (2 + pow(4, d, 3) * u_mod) % 3 == 1')
        failures.append({'d': d, 'r': r, 'second_valuation': 0})
    print(json.dumps({'tail_tests': len(tails), 'lifted_exponent_classes': len(exponents), 'literal_sparse_exponents': [r['r'] for r in exponents if r['literal_replayed']], 'failure_family_checked_through_d': 30}, indent=2))
