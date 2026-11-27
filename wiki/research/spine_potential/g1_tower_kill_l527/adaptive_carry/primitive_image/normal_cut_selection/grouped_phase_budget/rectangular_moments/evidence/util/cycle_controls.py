"""Exact controls for the source-warrant and projective normalization."""
from exact_checks import require
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

def v2(n):
    n = abs(n)
    if not n:
        return None
    return (n & -n).bit_length() - 1

def shortcut(x, a, eta):
    return (a * x + eta) // 2 if x & 1 else x // 2

def run():
    rows = []
    for a, eta, d, g, m in ((3, 1, 1, 1, 1), (3, -1, 2, 1, 1), (5, 1, 2, 3, 1)):
        numerator = 2 ** d * m - eta
        require(numerator % (a - 2) == 0, 'numerator % (a - 2) == 0')
        x = numerator // (a - 2)
        y = (a - 2) * x + eta
        require(y == 2 ** d * m, 'y == 2 ** d * m')
        require(2 ** (g + d) * m == a ** d * m + eta * (2 ** g - 1), '2 ** (g + d) * m == a ** d * m + eta * (2 ** g - 1)')
        w = []
        z = x
        for _ in range(d + g):
            w.append(z & 1)
            z = shortcut(z, a, eta)
        require(z == x and w == [1] * d + [0] * g, 'z == x and w == [1] * d + [0] * g')
        for mu in (1, 2, 6, 45):
            require(mu * (x - x) == 0, 'mu * (x - x) == 0')
            H = 10
            pair = (3, 2 ** H - 3 * x)
            require(gcd(*pair) == 1, 'gcd(*pair) == 1')
            val = pair[0] * x + pair[1]
            require(val == 2 ** H, 'val == 2 ** H')
            require(v2(mu * val) == H + v2(mu), 'v2(mu * val) == H + v2(mu)')
            require(gcd(mu * pair[0], mu * pair[1]) == mu, 'gcd(mu * pair[0], mu * pair[1]) == mu')
            arbitrary = (3, 1 - 3 * x)
            require(arbitrary[0] * x + arbitrary[1] == 1, 'arbitrary[0] * x + arbitrary[1] == 1')
            require(v2(mu * (arbitrary[0] * x + arbitrary[1])) == v2(mu), 'v2(mu * (arbitrary[0] * x + arbitrary[1])) == v2(mu)')
        rows.append(dict(multiplier=a, offset=eta, seed=x, depth=d, gap=g, word=w, H1=False, reason='periodic bounded depths', state_filter=(y - eta) % (a - 2) == 0))
    require(F(9 * (7 - 7), 4096) == 0, 'F(9 * (7 - 7), 4096) == 0')
    require(F(9 * (8 - 7), 4096) == F(9, 4096), 'F(9 * (8 - 7), 4096) == F(9, 4096)')
    for H in range(1, 12):
        for rho in range(2 ** H):
            least = rho or 2 ** H
            charge = least ** 2
            require(charge <= 2 ** (2 * H), 'charge <= 2 ** (2 * H)')
    out = dict(cycles=rows, seed_seven_root='9(s-7)/4096', seed_seven_value=0, prefix_charge_example='B(P)=(least positive realizer of P)^2 <= 2^(2H)', conclusion='No claimed source or root exclusion follows from clearing or charge finiteness.')
    (Path(__file__).resolve().parent.parent / 'output' / 'controls.json').write_text(json.dumps(out, indent=2) + '\n')
    print('Exact cyclic, source-warrant, full-content and finite-charge controls passed.')
