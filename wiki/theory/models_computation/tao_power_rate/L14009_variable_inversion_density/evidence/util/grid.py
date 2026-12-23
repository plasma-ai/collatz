"""Round logarithms upwards on the binary grid."""

from math import isqrt
from pathlib import Path

if not __debug__:
    raise ValueError('Enable assertions')
Q = 1 << 20
H = 1 << 74


def lg(a, b):
    # At the end (a/b)^Q <= x/H times 2^n.
    x = (H * a + b - 1) // b
    if x < H:
        raise ArithmeticError('log input')
    n = 0
    for _ in range(20):
        x = (x * x + H - 1) // H
        j = x.bit_length() - 75
        x = (x + (1 << j) - 1) >> j
        n = 2 * n + j
    if x > 2 * H:
        raise ArithmeticError('log output')
    return n + 1


for j in range(97):
    print(lg(H + isqrt((H * H) << j) + 1, 2 * H) if j else 0)
src = Path(__file__).resolve().parents[1] / 'assets' / 'stationary.txt'
w, h = zip(*(map(int, l.split()) for l in src.read_text().splitlines()))
if len(w) != 2187:
    raise ArithmeticError('weight count')
for x in range(6561):
    if not x % 3:
        print(0, 0)
        continue
    r = 3 * h[(2 * x - 1) // 3 % 2187] if x % 3 == 2 else 0
    print(Q * r // w[x % 2187], lg(2 * sum(w), 1458 * w[x % 2187]))
