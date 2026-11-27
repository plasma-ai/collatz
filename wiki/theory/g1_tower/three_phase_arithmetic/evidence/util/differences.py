"""Coefficientwise finite differences, factorial gain, and precision checks."""
from fractions import Fraction
from common import ck, order, vp

def vfact(r, p):
    s = 0
    while r:
        r //= p
        s += r
    return s

def ilog(r, p):
    k = 0
    while r >= p:
        r //= p
        k += 1
    return k

def analytic_bound(r, p, s):
    if not r:
        return 0
    c = Fraction(s) - Fraction(1, p - 1)
    v = c * (r // 2)
    return max(0, vfact(r, p) - ilog(r, p) + (v.numerator + v.denominator - 1) // v.denominator)

def test(mult, p, max_r, N=300):
    m = order(mult, p)
    H = 3 * m
    eps = (-1) ** (m + 1)
    max_j = (max_r + 3) * H
    ck(pow(2, H, p) == eps % p, 'exact arithmetic')
    s = min(vp(mult ** m - 2 ** m, p), vp(2 ** H - eps, p))
    mod = p ** N
    q = mult * pow(2, -1, mod) % mod
    aa = [1]
    bb = [mod - 1]
    for j in range(1, max_j + 1):
        u = pow(q, 1 + (j + 2) // 3, mod)
        aa.append(u * aa[-1] % mod)
        bb.append((u * bb[-1] - pow(2, j, mod)) % mod)
    bad = []
    tight = 0
    rows = []
    for r in range(max_r + 1):
        z = min((vp(t, p) for t in aa + bb))
        ck(z < N, (mult, p, r, 'precision exhausted'))
        proved = analytic_bound(r, p, s)
        ck(z >= proved, (mult, p, r, z, proved))
        exact = s * (r // 2) + vfact(r // 2, p)
        if z < exact:
            bad.append([r, z, exact])
        if z == exact:
            tight += 1
        if r % 20 == 0:
            rows.append([r, z, proved, exact])
        aa = [(aa[t + H] - eps * aa[t]) % mod for t in range(len(aa) - H)]
        bb = [(bb[t + H] - eps * bb[t]) % mod for t in range(len(bb) - H)]
    return {'a': mult, 'p': p, 'H': H, 'r_max': max_r, 'precision': N, 'analytic_bound_pass': True, 'exact_guess_failures': bad, 'exact_guess_tight_count': tight, 'sample_rows_r_order_proved_guess': rows}
