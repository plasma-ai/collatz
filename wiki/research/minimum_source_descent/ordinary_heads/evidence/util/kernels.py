"""Exact sums over one full even-step period."""
from fractions import Fraction as F

def exact_table(J, old):
    if J == 0:
        return [F(1)]
    mod = 3 ** J
    period = 2 * 3 ** (J - 1)
    out = []
    for r in range(mod):
        val = F(0)
        rr = r
        for e in range(period):
            if rr % 3 == 2:
                val += F(9, 4 ** (e + 1)) * old[(2 * rr - 1) // 3 % (mod // 3)]
            rr = 2 * rr % mod
        out.append(val / (1 - F(1, 4 ** period)))
    return out
