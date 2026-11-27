"""Phase price: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from math import gcd, log2
from boundary import source, conv, reset_source, v2


def vp(x, p):
    require(x, 'phase_price: exact obligation 12')
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def case(m):
    D = 4 * m
    t = 3 * m
    k = 2 * m * (m - 1) - 3
    e = 4 * m - 8
    d = m - 1
    T = e + k + 8 * m + 5
    V = T - t
    c, pre = source('ramp', 4 * (m - 2), 5 * D + 100)
    require(pre[:3] == (k - d, e, d), 'phase_price: exact obligation 29')
    F = sum((a * 2**j * 3 ** (k - j) for j, a in enumerate(pre[3])))
    a = 2**t * 3**m
    b = 2**t * (3**m - 2 ** (m + 1))
    u = 3**k * b
    v = F * b + 2 ** (e + k) * a
    g = gcd(u, v)
    require(u > 0 and v > 0, 'phase_price: exact obligation 36')
    require(vp(g, 3) == d and v2(g) == t, 'phase_price: exact obligation 37')
    require(vp(u // g, 3) == k - d, 'phase_price: exact obligation 38')
    mod = 2 ** (V + 1)
    original = reset_source('ramp', 4, 1, V + 3)
    rho = (
        -sum(
            (
                a * pow(2, j + 1, mod) * pow(3, -j - 1, mod)
                for j, a in enumerate(original)
            )
        )
        % mod
    )
    require((u // g * rho + v // g) % mod == 2**V, 'phase_price: exact obligation 42')
    require(3**12 > 2**19, 'phase_price: exact obligation 44')
    bound_numerator = -14 * m * m + 141 * m - 34
    if m >= 10:
        require(bound_numerator < 0, 'phase_price: exact obligation 47')
    return dict(
        m=m,
        k=k,
        d=d,
        precision=V,
        primitive_slope_v3=k - d,
        exact_slope_height_bits=log2(u // g),
        margin_upper=V - (k - d) * log2(3),
        rational_margin_upper=f'{bound_numerator}/12',
        positive_coefficients=True,
    )
