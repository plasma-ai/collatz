"""Upper coefficients for exponential moments of the inverse mask."""

from fractions import Fraction as F
from math import ceil
from pathlib import Path

data = Path(__file__).resolve().parents[1] / 'assets' / 'stationary.txt'
w, h = zip(
    *(map(int, row.split()) for row in data.read_text().splitlines()), strict=True
)
M = len(w)
Q = 2**31


def root(x, p):
    if not x:
        return 0
    y = ceil(Q * float(x) ** (1 / p)) + 1
    if x * Q**p > y**p:
        raise ArithmeticError('root rounded inward')
    return y


for x in range(3 * M):
    if x % 3 == 0:
        print(*([0] * 6))
        continue
    y = 2 * x % M
    z = ((2 * x - 1) // 3) % M
    r = F(3 * h[z], w[x % M]) if y % 3 == 1 else F()
    a, b = F(w[y] - h[y], w[y]), F(h[z], w[z]) if r else F()
    if F(w[y] - h[y], w[x % M]) != 1 - r:
        raise ArithmeticError('reverse transition')
    print(
        ceil(Q * (1 - r)),
        root(2 * r**25, 25),
        root((1 - r) ** 100 * a**7, 100),
        root(r**100 * b**7, 100),
        root(4 * r**125, 125),
        root(r**125 / 4, 125),
    )
