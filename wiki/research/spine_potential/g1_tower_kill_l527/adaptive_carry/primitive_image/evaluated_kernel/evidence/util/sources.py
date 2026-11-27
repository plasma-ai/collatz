"""Exact formal source definitions and full-prefix primitive pullback."""
from fractions import Fraction as F
from math import gcd, log2
from functools import lru_cache
from exact import require


@lru_cache(None)
def tape(family):
    if family.startswith('tm'):
        anchor = int(family[2:])
        ds = [4]
        for i in range(1200):
            ds.append(ds[-1] + 1 + i.bit_count() % 2)
        return (ds, anchor)
    if family.startswith('burst'):
        block = int(family[5:])
        ds = []
        anchor = 0
        from math import isqrt
        for i in range(200):
            D = 16 + i
            ceilroot = isqrt(D) + (isqrt(D) ** 2 < D)
            count = (3 * (D + 1) - ceilroot - 2) // 4
            if i == block:
                anchor = len(ds)
            ds += [D] + [1] * count
        return (ds, anchor)
    raise ValueError(family)

def e(k, family='p2'):
    if family == 'p2':
        return k * (k + 1) // 2 + k // 2 * ((k + 1) // 2)
    if family.startswith('ap'):
        return int(family[2:]) * k * (k + 1) // 2
    ds, anchor = tape(family)
    return sum(ds[anchor + 1:anchor + k + 1]) - k * ds[anchor]

def v2(n):
    require(n, 'exact arithmetic obligation')
    n = abs(n)
    return (n & -n).bit_length() - 1

def residue(D, P, family='p2'):
    mod = 1 << P
    inv = pow(3, -1, mod)
    s = k = 0
    while k * (D + 1) + e(k, family) < P:
        K = k * D + e(k, family)
        s = (s + (1 << k + K) * pow(inv, K, mod)) % mod
        k += 1
    return s

def prefix(D, family='p2'):
    """Use one P2 word starting with depth 4 or 5, at an even anchor."""
    if family == 'p2':
        d0 = 4 + (D - 4) % 3
        require(d0 in (4, 5, 6) and D >= d0, 'exact arithmetic obligation')
        n = 2 * ((D - d0) // 3)
        ds = [d0 + i + i // 2 for i in range(n + 1)]
    else:
        ds, n = tape(family)
        d0 = ds[0]
        require(ds[n] == D, 'exact arithmetic obligation')
    a, b, t = (1, 0, 0)
    for i in range(n):
        d = ds[i]
        for _ in range(d):
            a, b = (3 * a, 3 * b + (1 << t))
            t += 1
        t += 1
    require(a == 3 ** (t - n), 'exact arithmetic obligation')
    return (a, b, t, d0, n)

def record(U, V, D, P, family='p2', pull=True):
    gg = gcd(U, V)
    require(gg, 'exact arithmetic obligation')
    U, V = (U // gg, V // gg)
    rho = residue(D, P, family)
    val = (U * rho + V) % (1 << P)
    require(val, 'increase precision to certify the valuation')
    nu = v2(val)
    row = dict(U=str(U), V=str(V), exact_valuation=nu, height_bits=(abs(U) + abs(V)).bit_length(), surplus=nu - log2(abs(U) + abs(V)), local_bank_root=str(F(V, 3 ** D * U)) if U else None, local_root_admissible=bool(U and V % (3 ** D * U) == 0 and (V // (3 ** D * U) > 0)))
    if pull and (not family.startswith('ap')):
        a, b, t, d0, n = prefix(D, family)
        AA = -U * 3 ** D * a
        BB = -U * 3 ** D * (b + (1 << t)) + V * (1 << t + D)
        content = gcd(AA, BB)
        A, B = (AA // content, BB // content)
        horizon = P + t + D
        source = (-(1 << t) - (1 << D + t) * rho * pow(3 ** D, -1, 1 << horizon) - b) * pow(a, -1, 1 << horizon) % (1 << horizon)
        value = (A * source + B) % (1 << horizon)
        require(value and v2(value) == t + D + nu - v2(content), 'exact arithmetic obligation')
        row['original'] = dict(A=str(A), B=str(B), full_content=str(content), valuation=t + D + nu - v2(content), height_bits=(abs(A) + abs(B)).bit_length(), surplus=t + D + nu - v2(content) - log2(abs(A) + abs(B)), initial_depth=d0, anchor=n, prefix_time=t, root=str(F(-B, A)) if A else None, root_is_positive_integer=bool(A and B % A == 0 and (-B // A > 0)))
    return row
