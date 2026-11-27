"""First test of recurrence/Hankel replacement, with complete prefix cost.

These are selected rows, not an optimum over primitive combinations.
"""
from exact_checks import require
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json
import sys
from flint import fmpq_mat
from first_tests import source, coefficients
sys.set_int_max_str_digits(0)
OUT = Path(__file__).resolve().parents[1] / 'output'

def data(ds):
    S = [0]
    T = [0]
    E = [0]
    for j in range(len(ds) - 1):
        S.append(S[-1] + ds[j])
        T.append(T[-1] + 1 + ds[j + 1])
        E.append(3 ** ds[j] * E[-1] + 2 ** T[-2])
    return (S, T, E)

def test(kind, start, n):
    ds = [4]
    for i in range(start + 2 * n + 3):
        ds.append(ds[-1] + 1 + (i.bit_count() % 2 if kind == 'tm' else 0))
    S, T, E = data(ds)
    local = ds[start:]
    ls, lt, le = data(local)
    u = [F(e, 3 ** s) for e, s in zip(le, ls)]

    def determinant(shift):
        return F(str(fmpq_mat([[str(u[i + j] + shift) for j in range(n)] for i in range(n)]).det()))
    b = determinant(0)
    a = determinant(1) - b
    require(a and b, 'a and b')
    clear = lcm(a.denominator, b.denominator)
    aa, bb = (int(a * clear), int(b * clear))
    content = gcd(aa, bb)
    aa //= content
    bb //= content
    if aa < 0:
        aa = -aa
        bb = -bb
    V = n * lt[n - 1] - (n - 1) * lt[n - 2]
    require(aa % 2 and bb % 2, 'aa % 2 and bb % 2')
    A = aa * 3 ** S[start]
    B = aa * E[start] + bb * 2 ** T[start]
    originalA = A
    originalB = A + 2 ** ds[0] * B
    g = gcd(originalA, originalB)
    originalA //= g
    originalB //= g
    H = T[start] + V + ds[0]
    require(g % 2 == 1, 'g % 2 == 1')
    depths = ds[:]
    while sum(depths) + len(depths) <= H + 1:
        i = len(depths) - 1
        depths.append(depths[-1] + 1 + (i.bit_count() % 2 if kind == 'tm' else 0))
    w = []
    for d in depths:
        w += [1] * d + [0]
    rho = source(w[:H + 1])
    val = (originalA * rho + originalB) % (1 << H + 1)
    require(val == 1 << H, 'val == 1 << H')
    height = abs(originalA) + abs(originalB)
    bits = height.bit_length()
    row = dict(kind=kind, start=start, depth=ds[start], order=n, precision=H, height_bits=bits, surplus_interval=[H - bits, H - bits + 1], slope=str(originalA), intercept=str(originalB), full_pullback_content=str(g), negative_root=originalA * originalB > 0)
    print(kind, start, n, 'V', H, 'height', bits, 'surplus', row['surplus_interval'], flush=True)
    return row

def geometric():
    ds = [10]
    for _ in range(12):
        ds.append((8 * ds[-1] + 4) // 5)
    w = []
    for d in ds:
        w += [1] * d + [0]
    rows = []
    for j in range(1, 11):
        D = sum(ds[:j])
        N = D + ds[j] - 1
        H = N + j + 1
        f = coefficients(w, N + 1)
        require(all((c == 0 for c in f[D + 1:N])), 'all((c == 0 for c in f[D + 1:N]))')
        A = 3 ** D
        B = A + sum((c * 2 ** k * 3 ** (D - k) for k, c in enumerate(f[:D + 1])))
        require(gcd(A, B) == 1 and A % 6 == 3 and B % 3 and (B > 0), 'gcd(A, B) == 1 and A % 6 == 3 and B % 3 and (B > 0)')
        rho = source(w[:H + 1])
        require((A * rho + B) % (1 << H + 1) == 1 << H, '(A * rho + B) % (1 << H + 1) == 1 << H')
        require(3 * ds[j + 1] - 5 * ds[j] - 2 < 0, '3 * ds[j + 1] - 5 * ds[j] - 2 < 0')
        require(3 ** 5 < 2 ** 8, '3 ** 5 < 2 ** 8')
        gain = F(1 << H, A)
        rows.append(dict(anchor=j, D=D, N=N, H=H, gain_floor_bits=H - A.bit_length(), weighted_cost=str(A), negative_root=True))
        print('geometric', j, 'D', D, 'H', H, 'gain floor bits', H - A.bit_length(), flush=True)
    return rows
