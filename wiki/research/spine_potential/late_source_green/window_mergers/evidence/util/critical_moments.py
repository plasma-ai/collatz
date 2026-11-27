"""Exact weak fourth-moment and normalized-merger control witnesses.

Only integer/Fraction arithmetic determines pass/fail. Decimal numbers are
presentation, not certified enclosures. Run under the memory wrapper.
"""

from fractions import Fraction
from math import comb
import json


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def weak_fourth(t, multiplier=3):
    tail = 0
    numerator = 0
    argmax = -1
    for k in range(t, -1, -1):
        tail += comb(t, k)
        v = multiplier**k * tail
        if v > numerator:
            numerator, argmax = v, k
    return Fraction(numerator, 4**t), argmax


def window(m, sign):
    h = max(1, m.bit_length() - 1)
    x, odds = m, 0
    for _ in range(h):
        if x % 2:
            x = (3 * x + sign) // 2
            odds += 1
        else:
            x //= 2
    return x, Fraction(3**odds, 2**h)


for sign in (1, -1):
    rows = []
    for m in (5, 20):
        y, lam = window(m, sign)
        d4 = lam * m / y
        rows.append(dict(m=m, y=y, multiplier=str(lam), d_fourth=str(d4)))
    require(rows[0]['y'] == rows[1]['y'], 'sources must merge')
    require(rows[0]['d_fourth'] == rows[1]['d_fourth'], 'equal normalized weight')
    require(
        Fraction(rows[0]['d_fourth'])
        == (Fraction(15, 16) if sign == 1 else Fraction(9, 8)),
        'native normalized control',
    )
    print(json.dumps(dict(test='normalized_merge_control', sign=sign, rows=rows)))

for t in list(range(1, 65)) + [96, 128, 192, 256, 384, 512, 768, 1024]:
    f4, k = weak_fourth(t)
    require(f4 <= 1, 'critical fourth moment is one')
    require(t * f4 * f4 <= 81, 'weak-moment bound 9/sqrt(t)')
    f5, k5 = weak_fourth(t, 5)
    require(f5 >= Fraction(3, 2) ** t / (t + 1), 'native five growth lower bound')
    if t in [1, 2, 4, 8, 12, 16, 18, 32, 64, 128, 256, 512, 1024]:
        print(
            json.dumps(
                dict(
                    test='critical_weak_moment',
                    t=t,
                    maximum_k=k,
                    weak_fourth=float(f4),
                    weak_norm=float(f4) ** 0.25,
                    scaled_fourth=float(f4) * t**0.5,
                    five_maximum_k=k5,
                    five_weak_fourth=float(f5),
                )
            )
        )

# First- and fourth-root values are not needed to certify these signs.
p = Fraction(7, 5)
gamma = Fraction(5, 4) * p - 1
require(gamma == Fraction(3, 4), 'spatial energy exponent')
require(gamma - p / 2 == Fraction(1, 20), 'source-only spatial budget exponent')
require(
    Fraction(5, 4) * Fraction(4, 3) - 1 - Fraction(2, 3) == 0,
    'critical source-only budget exponent',
)
print(
    json.dumps(
        dict(
            test='budget_exponents',
            p=str(p),
            gamma=str(gamma),
            source_only_exponent=str(gamma - p / 2),
        )
    )
)

for K in [4, 8, 12, 20, 40, 80]:
    # a_K = v + 2^(-K/2) delta_(2^(K+1)-1) has uniformly bounded
    # Lorentz concentration on its input bands. Its extra source price
    # is artificial, so this refutes cone invariance, not actual-v drift.
    m = 2 ** (K + 1) - 1
    y, lam = window(m, 1)
    require(
        y == 2 * 3**K - 1 and lam == Fraction(3, 2) ** K,
        'Lorentz perturbation follows actual top-atom window',
    )
    extra_fourth = Fraction(1, 2) ** (2 * K) * lam
    input_lorentz_fourth = 2**K * Fraction(1, 2) ** (2 * K)
    output_background_fourth = Fraction(1, 3) ** K
    require(
        input_lorentz_fourth == Fraction(1, 2) ** K,
        'input concentration price stays at its band scale',
    )
    require(
        extra_fourth / output_background_fourth == Fraction(9, 8) ** K,
        'output spike outruns the v-band mass scale',
    )
    print(
        json.dumps(
            dict(
                test='lorentz_cone_obstruction',
                K=K,
                m=m,
                y=y,
                input_extra_price_fourth=str(Fraction(1, 2) ** (2 * K)),
                output_extra_fourth=str(extra_fourth),
                fourth_power_ratio_to_background_scale=str(Fraction(9, 8) ** K),
            )
        )
    )
