"""Exact source-conditioned coverage and the proper scope of word moments."""
from .check import require, WORDS

import json
from fractions import Fraction as F
from pathlib import Path

def affine(word, c=1, a=3):
    mul, carry, den = (1, 0, 1)
    for bit in word:
        if bit == 'O':
            mul *= a
            carry = a * carry + c * den
        den *= 2
    return (mul, carry, den)

def guard(coef, offset, word):
    mul, carry, den = affine(word)
    require(coef % 2, 'conditioned.py: coef % 2')
    return (-(mul * offset + carry) * pow(mul * coef, -1, den) % den, len(word))

def follow(x, word, c=1, a=3):
    require(isinstance(x, int) and x > 0, 'conditioned.py: isinstance(x, int) and x > 0')
    for bit in word:
        require((x % 2 == 1) == (bit == 'O'), "conditioned.py: (x % 2 == 1) == (bit == 'O')")
        x = (a * x + c) // 2 if bit == 'O' else x // 2
    return x

def crt(x, m, y, n):
    return x + m * ((y - x) * pow(m, -1, n) % n)

def conditioned():
    data = json.loads(WORDS.read_text())
    p, q = (data['pair_merger']['P'], data['pair_merger']['Q'])
    v = 'OOOOEOOOEEE'
    b = 'EO' + v * 5
    companions = ''.join(data['first_blocks'])
    require(guard(3, -17, p) == (int(data['pair_merger']['R']), 86), "conditioned.py: guard(3, -17, p) == (int(data['pair_merger']['R']), 86)")
    rows = []
    for r in (37, 76, 150):
        for t in (1, 2, 7):
            base = b * (7 * t)
            c = 3 ** (7 * r + 1)
            r0, l0 = guard(c, -17, base)
            r1, l1 = guard(c, -17, base + p)
            require(l0 == 399 * t and l1 - l0 == 86, 'conditioned.py: l0 == 399 * t and l1 - l0 == 86')
            require(r1 % 2 ** l0 == r0 and r0 % 2 == 1, 'conditioned.py: r1 % 2 ** l0 == r0 and r0 % 2 == 1')
            w3 = 47 * pow(2 ** (11 * r + 3), -1, 27) % 27
            w = crt(r1, 2 ** l1, w3, 27)
            n = (2 ** (11 * r + 3) * w - 47) // 3
            require(n % 9 == 0, 'conditioned.py: n % 9 == 0')
            h = (8 * n + 27) // 9
            require(0 < h < n, 'conditioned.py: 0 < h < n')
            x = follow(n, 'OOE' + v * r + base + p)
            require(x == follow(h, 'OOEO' + v * r + companions * t + q), "conditioned.py: x == follow(h, 'OOEO' + v * r + companions * t + q)")
            lower = F(3 ** 54, 2 ** 89) * F(2187, 2048) ** r * F(3 ** 36, 2 ** 57) ** (7 * t)
            require(F(x, n) > lower, 'conditioned.py: F(x, n) > lower')
            fraction = F(1, 3 * 2 ** 86)
            rows.append(dict(r=r, t=t, base_bits=l0, paid_bits=l1, conditional_fraction=str(fraction), altitude_lower_bound_floor=lower.numerator // lower.denominator, n_bits=n.bit_length()))
    return rows

def run_guard_avoidance():
    """Arbitrarily many native B blocks do not force the merger's guard."""
    data = json.loads(WORDS.read_text())
    residue = int(data['pair_merger']['R'])
    v = 'OOOOEOOOEEE'
    b = 'EO' + v * 5
    aa, dd = (3 ** 36, 2 ** 57)
    const = 70 * 3 ** 35 - 17 * dd
    rows = []
    r = 37
    for t in (1, 2, 7):
        count = 7 * t
        rr, bits = guard(3 ** (7 * r + 1), -17, b * count + 'O')
        w3 = 47 * pow(2 ** (11 * r + 3), -1, 27) % 27
        w = crt(rr, 2 ** bits, w3, 27)
        n = (2 ** (11 * r + 3) * w - 47) // 3
        h = (8 * n + 27) // 9
        require(0 < h < n, 'conditioned.py: 0 < h < n')
        y = 3 ** (7 * r) * w
        for j in range(count + 1):
            require(y % 2 ** 86 != residue, 'conditioned.py: y % 2 ** 86 != residue')
            displacement = (aa - dd) * (3 * y - 17) + const
            valuation = (displacement & -displacement).bit_length() - 1
            require(valuation == 57 * (count - j), 'conditioned.py: valuation == 57 * (count - j)')
            if j < count:
                numerator = aa * y + 19 * 3 ** 34
                require(numerator % dd == 0, 'conditioned.py: numerator % dd == 0')
                y = numerator // dd
        require(y % 2 == 0, 'conditioned.py: y % 2 == 0')
        require(follow(n, 'OOE' + v * r + b * count) == 3 * y - 17, "conditioned.py: follow(n, 'OOE' + v * r + b * count) == 3 * y - 17")
        rows.append(dict(r=r, t=t, exact_B_blocks=count, guard_bits=bits, merger_guard_absent_at_all_B_boundaries=True, terminal_Y_even=True, n_bits=n.bit_length()))
    return rows

def first_crossing(rho, horizon=300):
    live = {0: 1}
    mass = F(0)
    qmass = F(0)
    for length in range(1, horizon + 1):
        nxt = {}
        for k, count in live.items():
            for odd in (0, 1):
                kk = k + odd
                if rho * 2 ** length < 3 ** kk:
                    require(odd == 1, 'conditioned.py: odd == 1')
                    mass += F(count, 3 ** kk)
                    qmass += F(count * 3 ** kk, 4 ** length)
                else:
                    nxt[kk] = nxt.get(kk, 0) + count
        live = nxt
    require(F(4, 9 * rho * rho) * qmass <= mass <= qmass / (rho * rho), 'conditioned.py: F(4, 9 * rho * rho) * qmass <= mass <= qmass / (rho * rho)')
    require(qmass <= 1, 'conditioned.py: qmass <= 1')
    return dict(rho=rho, horizon=horizon, mass=float(mass), scaled_mass=float(mass * rho * rho), q_crossed=float(qmass))

def seed():
    f = 'OEEOEEEEOEO'
    g = 'EOEEOEOOOEE'
    af, cf, df = affine(f)
    ag, cg, dg = affine(g)
    require(df == dg == 2048 and 3 * af == ag == 243 and (cf - af == cg == 1810), 'conditioned.py: df == dg == 2048 and 3 * af == ag == 243 and (cf - af == cg == 1810)')
    rf = -(cf - af) * pow(3 * af, -1, df) % df
    rg = -cg * pow(ag, -1, dg) % dg
    require(rf == rg == 1754, 'conditioned.py: rf == rg == 1754')
    a3, c3, d3 = affine(f[:3])
    require((a3, c3, d3) == (3, 1, 8), 'conditioned.py: (a3, c3, d3) == (3, 1, 8)')
    for u in (0, 1, 10):
        m = 2048 * u + 1754
        require(follow(3 * m - 1, f) == follow(m, g) == (243 * m + 1810) // 2048, 'conditioned.py: follow(3 * m - 1, f) == follow(m, g) == (243 * m + 1810) // 2048')
        require(follow(3 * m - 1, 'OEE') == (9 * m - 2) // 8 < 2 * m - 1, "conditioned.py: follow(3 * m - 1, 'OEE') == (9 * m - 2) // 8 < 2 * m - 1")
    af, cf, df = affine(f, -1)
    ag, cg, dg = affine(g, -1)
    rf = -(cf - 2 * af) * pow(3 * af, -1, df) % df
    rg = -cg * pow(ag, -1, dg) % dg
    require(rf != rg, 'conditioned.py: rf != rg')
    return dict(plus_guard=1754, modulus=2048, first_descent_formula='(9m-2)/8 < 2m-1 for m>=1', minus_upper_guard=rf, minus_lower_guard=rg)

def controls():

    def cycle(seed, a, c):
        seen = []
        x = seed
        while x not in seen:
            seen.append(x)
            x = (a * x + c) // 2 if x % 2 else x // 2
        return set(seen[seen.index(x):])
    rows = []
    for a, c, upper in ((3, -1, 7), (5, 1, 13)):
        low = cycle(3, a, c)
        high = cycle(upper, a, c)
        require(low.isdisjoint(high), 'conditioned.py: low.isdisjoint(high)')
        rows.append(dict(a=a, c=c, driver_cycle=sorted(low), upper_cycle=sorted(high)))
    return rows
