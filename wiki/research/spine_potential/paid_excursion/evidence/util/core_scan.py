"""Bounded exact modular scan of original sources 2^a*3^b*d-1.

Only a finite parity prefix is computed. The positive original integer is
specified symbolically, including its exact price coordinates. No residue
representative is substituted into that source price.
"""

from fractions import Fraction as F
from pathlib import Path

from .records import need


HERE = Path(__file__).resolve().parent


def scan(B, H):
    mask = (1 << H) - 1
    powers = [1]
    for b in range(B):
        powers.append((3 * powers[-1]) & mask)
    counters, linear_counters = [], []
    count = states = capped = 0
    maximum = F(0)
    witness = None
    for a, d in [(2, 5), (5, 1), (3, 7), (4, 1)]:
        for b, power in enumerate(powers):
            count += 1
            r = ((1 << a) * d * power - 1) & mask
            x, P, Q, o = r, 1, 1, 0
            price_fixed = 3 ** (3 * a) * (d + 1) ** 3
            for u in range(H + 1):
                if P < Q:
                    break
                states += 1
                if u % 4 == 0:
                    num = P ** 3 * 2 ** (3 * a)
                    den = (Q * (u + 1)) ** 3 * price_fixed * (b + 1) ** 2
                    if num * maximum.denominator > maximum.numerator * den:
                        maximum = F(num, den)
                        witness = dict(a=a, b=b, d=d, u=u, o=o)
                    if num > den and len(counters) < 12:
                        counters.append(dict(a=a, b=b, d=d, u=u, o=o,
                                             ratio_cubed=str(F(num, den))))
                    if num > den * (b + 1) and len(linear_counters) < 12:
                        linear_counters.append(dict(a=a, b=b, d=d, u=u, o=o,
                                                    ratio_cubed=str(F(num, den * (b + 1)))))
                if u == H:
                    capped += 1
                    break
                eps = x % 2
                x = (3 * x + 1) // 2 if eps else x // 2
                P *= 3 if eps else 1
                Q *= 2
                o += eps
    need(count == 4 * (B + 1), "all prescribed symbolic sources scanned")
    return dict(exponent_limit=B, H=H, source_count=count, live_states=states,
                capped=capped, counters_two_thirds=counters,
                counters_linear=linear_counters, maximum_ratio_cubed=str(maximum), witness=witness)
