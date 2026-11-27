"""Exact local lifts of full-modulus high crossing excursions."""
from fractions import Fraction
from pathlib import Path
import json

def require(b, msg):
    if not b:
        raise ArithmeticError(msg)

def v2(x):
    return (abs(x) & -abs(x)).bit_length() - 1

def word_from_path(H, d, v, Y, ell):
    c = (1 << H) - 1
    h = c // d
    z = h * v
    out = []
    for j in range(20000000):
        num = 3 * z - c
        e = v2(num)
        if z == -h * Y and e == ell:
            out.append(e)
            return (h * v, out, -num // (1 << e))
        out.append(e)
        z = num // (1 << e)
    raise ArithmeticError('path cap')

def lift(H, v, word, s, verify=True):
    B = 1 << H
    c = B - 1
    R = 0
    A = 0
    m = len(word)
    for e in word:
        R = 3 * R + (1 << A)
        A += e
    N = 3 ** m
    E = A - H
    require(c * R == N * v + (1 << A) * s, 'endpoint equation')
    mod = 1 << A + 1
    sig = ((1 << E) * (B + s) - R) * pow(N, -1, mod) % mod
    require(sig % 2 == 1, 'odd residue')

    def replay(sig):
        l = B * sig + v
        sig0 = sig
        l0 = l
        for i, e in enumerate(word):
            if i == m - 1:
                ex, ey = (e + H, e - H)
            else:
                ex = ey = e
            require(v2(3 * l + 1) == ex and v2(3 * sig + 1) == ey, 'literal valuations')
            l = 3 * l + 1 >> ex
            sig = 3 * sig + 1 >> ey
        l, sig = (sig, l)
        require(l - B * sig == s and sig > 0, 'output pair')
        require(v2(l0 - sig0) == E, 'shadow valuation')
        return (l0, sig0, l, sig)
    if verify:
        pairs = [replay(sig + j * mod) for j in range(3)]
        require(all(((p[2] - p[0]) % 2 == 0 for p in pairs)), 'odd phase parity')
    else:
        pairs = []
    mu = Fraction(N, 1 << A)
    fix = (mu * v + Fraction(s, B)) / (c * (1 - mu)) if mu != 1 else None
    return dict(H=H, v=v, s=s, m=m, A=A, ell=word[-1], E=E, sigma=sig, mod=mod, shadow_residue=-v * pow(c, -1, 1 << E) % (1 << E), pairs=pairs, mu_lt_one=mu < 1, fix_lt_one=fix is not None and fix < 1, least_pair_both_large=sig >= 1 << E - 1, sigma_bits=sig.bit_length(), fix=str(fix) if fix and m < 100 else 'large')
if __name__ == '__main__':
    rows = []
    dat = json.loads((Path(__file__).resolve().parents[1] / 'assets/local_windows.json').read_text())
    for row in dat:
        H = row['H']
        d = row['N']
        for Y, ell, s, v in row['high']:
            v, w, s = word_from_path(H, d, v, Y, ell)
            z = lift(H, v, w, s)
            z['word'] = w
            rows.append(z)
    from cone import direct
    for J, m, H in [(2, 3, 13), (2, 3, 31), (2, 3, 49), (2, 3, 67), (3, 5, 16), (5, 12, 63)]:
        k = m - J - 1
        v, s, ell = direct(J, k, H)
        w = [1] * (J - 1) + [2] + [1] * k + [ell]
        z = lift(H, v, w, s)
        z['word'] = w
        rows.append(z)
    import sys
