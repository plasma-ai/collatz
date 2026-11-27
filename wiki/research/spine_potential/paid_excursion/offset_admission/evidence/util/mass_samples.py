from fractions import Fraction as F
import math
from source_ledger import child


def one(m, N, B, a=3):
    x, p, c = m, 1, 0
    L, U = F(0), B
    best = (F(0), 0)
    alive = 0
    for n in range(N + 1):
        if p < (1 << n):
            break
        H = 1 / (m + 1 + L) - 1 / (m + 1 + U)
        Z = (1 << n) * H
        if Z > best[0]:
            best = (Z, n)
        alive = n
        if n == N:
            break
        e = x % 2
        ch = child(x, p, c, n, L, U, e, B)
        if ch is None:
            break
        x, p, c, L, U = ch
    z, n = best
    exponent = int(4 * B)
    return dict(
        m=m,
        B=str(B),
        live_admitted=alive,
        n=n,
        mass=str(z),
        log2_mass=math.log2(z.numerator) - math.log2(z.denominator),
        excess=math.log2(z.numerator) - math.log2(z.denominator) - exponent,
        passes=z <= 1 << exponent,
        terminal=dict(x=str(x), p=str(p), c=str(c), L=str(L), U=str(U)),
    )
