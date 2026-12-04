"""Exact early native donation and its ternary price guard."""
from fractions import Fraction as F
from .common import N0,DN,v3,need

def walk(x, steps, a=3, sgn=1):
    values = [x]
    bits = []
    for _ in range(steps):
        bit = x % 2
        bits.append(bit)
        x = (a * x + sgn) // 2 if bit else x // 2
        values.append(x)
    return (values, bits)

def native_tests():
    sample = []
    for i in range(300):
        n = 27 + 48 * i
        R = n + 1
        m = 8 * n // 3 + 1
        s, sbits = walk(n, 4)
        d, dbits = walk(m, 7)
        need('sbits == [1, 1, 0, 1]', sbits == [1, 1, 0, 1])
        need('dbits == [1, 0, 1, 1, 1, 0, 0]', dbits == [1, 0, 1, 1, 1, 0, 0])
        need('s[-1] == d[-1] == (27 * n + 23) // 16', s[-1] == d[-1] == (27 * n + 23) // 16)
        r = v3(m + 1)
        Q = (m + 1) * 2 ** r // 3 ** r
        need('Q % 2 == 0 and Q % 3', Q % 2 == 0 and Q % 3)
        hd, hb = walk(Q - 1, r + 7)
        need('hb[:r] == [1] * r and hd[r] == m and (hd[-1] == s[-1])', hb[:r] == [1] * r and hd[r] == m and (hd[-1] == s[-1]))
        need('(Q < R) == (r >= 3) == (n % 1296 == 1275)', (Q < R) == (r >= 3) == (n % 1296 == 1275))
        if Q < R:
            need('Q < F(64, 81) * R', Q < F(64, 81) * R)
            sample.append(dict(n=n, R=R, m=m, r=r, Q=Q, source_clock=4, donor_clock=7 + r, common=s[-1]))
    controls = {}
    for a, sgn in ((3, -1), (5, 1)):
        n = 1275
        m = 8 * n // 3 + 1
        s, sb = walk(n, 4, a, sgn)
        d, db = walk(m, 7, a, sgn)
        need('sb != [1, 1, 0, 1] and s[-1] != d[-1]', sb != [1, 1, 0, 1] and s[-1] != d[-1])
        controls[f'{a},{sgn}'] = dict(source_bits=sb, donor_bits=db, source_end=s[-1], donor_end=d[-1])
    return dict(positive_tests=300, paid_examples=sample, controls=controls)

def parameter_tests():
    a, b = (2 ** 39, -3054839192054)
    modulus = 3 ** 27
    z = pow(2, N0, modulus)
    ratio = pow(2, DN, modulus)
    need('(ratio - 1) % 3 ** 24 == 0 and (ratio - 1) // 3 ** 24 % 3', (ratio - 1) % 3 ** 24 == 0 and (ratio - 1) // 3 ** 24 % 3)
    w0 = (a * z + b) // 3 ** 24 % 27
    deriv = a * z * ((ratio - 1) // 3 ** 24) % 27
    need('(w0, deriv) == (13, 20)', (w0, deriv) == (13, 20))
    rows = []
    for j in list(range(27)) + [25 + 27 * k for k in (1, 2, 10, 1000, 1000000)]:
        Z = pow(2, N0 + DN * j, 3 ** 70)
        numerator = a * Z + b
        need('numerator % 3 ** 24 == 0', numerator % 3 ** 24 == 0)
        W = numerator // 3 ** 24
        r = v3(W)
        need('r < 40', r < 40)
        need('W % 27 == (13 + 20 * j) % 27', W % 27 == (13 + 20 * j) % 27)
        need('(r >= 3) == (j % 27 == 25)', (r >= 3) == (j % 27 == 25))
        rows.append(dict(j=j, r=r, paid=r >= 3))
    return dict(w0=w0, derivative=deriv, modulus=27, paid_residue=25, checks=rows)
