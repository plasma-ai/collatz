"""Exact uniform paid sections on growing EC^r EEC^2 windows.

The symbolic check proves the local identities. The growing-level formula
is their exact EC-prefix pullback; finite tests also use actual cylinders
and original sources. No DIV or H2 occurrence assertion is tested here.
"""
import json
import sys
from math import gcd
from pathlib import Path
from selection_probes import Matrix, prefixes, pairs, form, val2
from sympy import symbols, expand

def local_row(ell, A, d):
    c = [0] * 9
    c[0] = 20 * A - 540 * d + (504 * A - 7776 * d) * ell
    c[2] = -5 * A + 99 * d + (-234 * A + 2592 * d) * ell
    c[4] = 9 * d + (67 * A - 1458 * d) * ell
    c[7] = (-5 * A + 162 * d) * ell
    return c

def growing_row(r, ell, A, d):
    H = 3 ** (r - 3)
    c = [0] * (2 * r + 3)
    local = local_row(H * ell, A, H * d)
    for j, v in enumerate(local):
        c[2 * (r - 3) + j] = v
    return c

def symbolic():
    ell, A, d = symbols('ell A d', integer=True)
    P = prefixes('EC' * 3 + 'EEC' * 2)
    c = local_row(ell, A, d)
    Fs = [tuple((expand(sum((c[j] * P[j + i][k] for j in range(9)))) for k in (0, 1))) for i in range(5)]
    s = 5 * A - 162 * d
    lam = 9 * (5 + 396 * ell)
    y = 2 + 128 * ell
    for i, q in enumerate((1, 3, 3, 9)):
        if not expand(Fs[i][0] - q * s) == 0:
            raise AssertionError('Failed obligation: expand(Fs[i][0] - q * s) == 0')
        if not expand(Fs[i][1] + q * s * y) == 0:
            raise AssertionError('Failed obligation: expand(Fs[i][1] + q * s * y) == 0')
    if not expand(Fs[4][0] - lam * A) == 0:
        raise AssertionError('Failed obligation: expand(Fs[4][0] - lam * A) == 0')
    if not expand(Fs[4][1] - lam * (-2 * A + 128 * d)) == 0:
        raise AssertionError('Failed obligation: expand(Fs[4][1] - lam * (-2 * A + 128 * d)) == 0')
    return {'local_forms': [[str(x) for x in f] for f in Fs]}

def growing_tests():
    n = 0
    examples = []
    for r in range(3, 16):
        H, D = (3 ** (r - 3), 4 ** (r - 3))
        ell0 = 7 * pow(H, -1, 32) % 32
        W = 'EC' * r + 'EEC' * 2
        P = prefixes(W)
        for h in (0, 1, 3, 100):
            ell = ell0 + 32 * h
            y = 2 + 128 * D * ell
            actual = pairs(y, len(W))
            if not [(a, b) for a, b, _ in actual] == P:
                raise AssertionError('Failed obligation: [(a, b) for a, b, _ in actual] == P')
            for A in (-65, -9, -1, 1, 3, 7, 17, 63, 65):
                for d in (-7, -1, 0, 1, 5):
                    if gcd(A, d) != 1:
                        continue
                    B = -2 * A + 128 * D * d
                    c = growing_row(r, ell, A, d)
                    Fs = [form(c, actual, i) for i in range(5)]
                    root = H * (5 * A - 162 * H * d)
                    for i, q in enumerate((1, 3, 3, 9)):
                        if not Fs[i] == (q * root, -q * root * y):
                            raise AssertionError('Failed obligation: Fs[i] == (q * root, -q * root * y)')
                    lam = 9 * H * (5 + 396 * H * ell)
                    if not Fs[4] == (lam * A, lam * B):
                        raise AssertionError('Failed obligation: Fs[4] == (lam * A, lam * B)')
                    if not gcd(*Fs[4]) == lam:
                        raise AssertionError('Failed obligation: gcd(*Fs[4]) == lam')
                    if not (root % 2 and lam % 2):
                        raise AssertionError('Failed obligation: root % 2 and lam % 2')
                    price = sum(map(abs, c))
                    bound = abs(A) * (25 + 810 * H * ell) + H * abs(d) * (630 + 11988 * H * ell)
                    if not price <= bound:
                        raise AssertionError('Failed obligation: price <= bound')
                    if A * ell + d != 0:
                        if not val2(Fs[4][0] * y + Fs[4][1]) == 2 * r + 1 + val2(A * ell + d):
                            raise AssertionError('Failed obligation: val2(Fs[4][0] * y + Fs[4][1]) == 2 * r + 1 + val2(A * ell + d)')
                    n += 1
                    if h == 0 and A == 1 and (d == -1):
                        examples.append(dict(r=r, ell=ell, y=y, A=A, B=B, scalar=lam, price=price, bound=bound))
    return dict(cases=n, examples=examples)

def original_tests():
    data = []
    for z, T in ((61356, 8), (69026, 5), (898, 0)):
        orig = pairs(z, T + 12)
        a, E, y = orig[T]
        if not (y - 2) % 128 == 0:
            raise AssertionError('Failed obligation: (y - 2) % 128 == 0')
        ell = (y - 2) // 128
        for v in (T + 7, T + 13, T + 25):
            av = max(1, 2 ** v // z)
            if av % 2 == 0:
                av += 1
            bv = 2 ** v - av * z
            g = gcd(a, av)
            A = av // g
            B = (a * bv - av * E) // (2 ** T * g)
            if not a * bv - av * E == B * 2 ** T * g:
                raise AssertionError('Failed obligation: a * bv - av * E == B * 2 ** T * g')
            if not (gcd(A, B) == 1 and (B + 2 * A) % 128 == 0):
                raise AssertionError('Failed obligation: gcd(A, B) == 1 and (B + 2 * A) % 128 == 0')
            d = (B + 2 * A) // 128
            c = local_row(ell, A, d)
            Fs = [form(c, orig[T:], i) for i in range(5)]
            theta = a // g
            lam = 9 * (5 + 396 * ell) * theta
            if not (Fs[0][0] % 2 and all((u * z + w == 0 for u, w in Fs[:4]))):
                raise AssertionError('Failed obligation: Fs[0][0] % 2 and all((u * z + w == 0 for u, w in Fs[:4]))')
            if not Fs[4] == (lam * av, lam * bv):
                raise AssertionError('Failed obligation: Fs[4] == (lam * av, lam * bv)')
            if not gcd(*Fs[4]) == lam:
                raise AssertionError('Failed obligation: gcd(*Fs[4]) == lam')
            if not val2(Fs[4][0] * z + Fs[4][1]) == v:
                raise AssertionError('Failed obligation: val2(Fs[4][0] * z + Fs[4][1]) == v')
            data.append(dict(z=z, T=T, v=v, local_direction=[A, B], primitive_original=[av, bv], scalar=lam, price=sum(map(abs, c)), value=2 ** v))
    return data
if __name__ == '__main__':
    result = dict(symbolic=symbolic(), growing=growing_tests(), original=original_tests())
    Path(sys.argv[1]).write_text(json.dumps(result, indent=2) + '\n')
    print(f"PASS: symbolic all-direction identities; {result['growing']['cases']} growing-level actual checks; {len(result['original'])} full original-prefix lifts")
