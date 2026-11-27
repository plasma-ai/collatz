"""Exact native exponents and complete scalar determinants."""

from fractions import Fraction
from pathlib import Path
import math
import sys
import flint

flint.ctx.threads = 1
sys.set_int_max_str_digits(0)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def require(ok, message='Exact obligation failed'):
    if not ok:
        raise ArithmeticError(message)


def log2int(x):
    if isinstance(x, Fraction):
        return log2int(x.numerator) - log2int(x.denominator)
    return math.log2(abs(int(x))) if x else float('-inf')


def word(name, length):
    if name == 'tm':
        return [j.bit_count() % 2 for j in range(length)]
    if name == 'zero':
        return [0] * length
    if name == 'p10':
        pattern = [1, 0, 1, 0, 0, 1, 0, 1, 0, 1]
        return [pattern[j % 10] for j in range(length)]
    if name == 'local0011_6':
        bits = [0] * length
        bits[105] = bits[106] = 1
        return bits
    raise ValueError(name)


def exponents(data):
    n, M, cols = data['n'], data['M'], data['columns']
    bits = data['bits']
    require(bits == word(data['word'], len(bits)), 'The original fixed word')
    require(all(bit in (0, 1) for bit in bits), 'Binary bits')
    require(len(bits) > M + n, 'Complete local word')
    C = [0]
    for bit in bits:
        C.append(C[-1] + bit)

    def u(h):
        require(0 <= M + h < len(C), 'Exponent source index')
        return h * (h - 1) // 2 + C[M + h] - C[M]

    U = [[u(i - k) for k in cols] for i in range(1, n + 1)]
    require(all(e >= 0 for row in U for e in row), 'Nonnegative exponents')
    return u, U


def scalar(u, n, columns, pivot, s=9):
    subsets = [tuple(sorted(pivot))]
    subsets += [
        tuple(sorted([x for x in pivot if x != j] + [k]))
        for j in pivot
        for k in columns
        if k not in pivot
    ]
    lower = min((sum((u(i - k) for i, k in enumerate(ss, 1))) for ss in subsets))
    upper = max(
        (sum((u(i - k) for i, k in enumerate(reversed(ss), 1))) for ss in subsets)
    )
    L = upper - lower
    rows, total = ([], 0)
    for i in range(1, n + 1):
        ee = [u(i - k) for k in pivot]
        top = max(ee)
        total += top
        rows.append([8**a * s ** (top - a) for a in ee])
    det = int(flint.fmpz_mat(rows).det())
    d = Fraction(det, 8**lower) * Fraction(s) ** (upper - total)
    require(d.denominator == 1, 'Exact obligation: d.denominator == 1')
    return dict(
        pivot=list(pivot), v=lower, W=upper, L=L, scalar=int(d), bits=log2int(d)
    )


def egcd(a, b):
    aa, bb = (abs(a), abs(b))
    x, y, xx, yy = (1, 0, 0, 1)
    while bb:
        q, rr = divmod(aa, bb)
        aa, bb = (bb, rr)
        x, xx = (xx, x - q * xx)
        y, yy = (yy, y - q * yy)
    return (aa, x * (1 if a >= 0 else -1), y * (1 if b >= 0 else -1))
