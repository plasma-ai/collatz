from exact import require
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
from random import Random
import json
import sys
from flint import fmpz_mat
from sources import record
from source_check import verify_forms

def val(n, p):
    require(n != 0, 'valuation of zero')
    n = abs(n)
    ans = 0
    while n % p == 0:
        n //= p
        ans += 1
    return ans

def p2(k):
    return k * (k + 1) // 2 + k // 2 * ((k + 1) // 2)

def image(e, N, c, D, family):
    q, z = (F(2, 3), 2 * F(2, 3) ** D)
    f = [q ** e(k) for k in range(N + c + 1)]
    contacts = []
    for k in range(N + 1, N + c + 1):
        row = [f[k - i] for i in range(N + 1)]
        den = lcm(*(x.denominator for x in row))
        row = [int(x * den) for x in row]
        g = gcd(*row)
        contacts.append([x // g for x in row])
    if c:
        mat = fmpz_mat(contacts).transpose()
        h, t = mat.hnf(transform=True)
        require(t * mat == h, 'kernel HNF transform')
        kernel = [[int(x) for x in row] for row in t.tolist()[c:]]
        require(all((not x for row in h.tolist()[c:] for x in row)), 'kernel tail')
        require(all((h[i, i] != 0 for i in range(c))), 'contact rank')
    else:
        kernel = [[int(i == j) for i in range(N + 1)] for j in range(N + 1)]
    require(all((sum((x * y for x, y in zip(a, b))) == 0 for a in contacts for b in kernel)), 'contact cancellation')
    kh = fmpz_mat(kernel).transpose().hnf()
    nullity = N + 1 - c
    require(all((int(kh[i, j]) == int(i == j) for i in range(nullity) for j in range(nullity))), 'kernel saturation')
    pairs = []
    for b in kernel:
        u = sum((b[i] * z ** i for i in range(N + 1)))
        aa = [sum((b[i] * f[k - i] for i in range(k + 1))) for k in range(N + 1)]
        v = -sum((aa[k] * z ** k for k in range(N + 1)))
        pairs.append((u, v))
    den = lcm(*(x.denominator for row in pairs for x in row))
    require(den == 3 ** (D * N + e(N - c)), 'exact denominator')
    mat = fmpz_mat([[int(x * den) for x in row] for row in pairs])
    hh = mat.hnf()
    rows = [[int(x) for x in row] for row in hh.tolist() if any(row)]
    require(len(rows) == 2, 'image rank')
    basis = fmpz_mat(rows)
    det = abs(int(basis.det()))
    P = (N + c + 1) * (D + 1) + (c + 1) * e(c + 1) - c * e(c)
    require(val(det, 2) == P, 'dyadic determinant')
    require(val(det, 3) == e(N - c), 'triadic determinant')
    require(all((row[0] % 3 ** e(N - c) == 0 for row in rows)), 'triadic first coordinate')
    if family == 'p2':
        rr = 1
        for j in range(1, c // 2 + 1):
            rr *= 3 ** (3 * j) - 2 ** (3 * j)
        require(det == 2 ** P * 3 ** e(N - c) * rr, 'whole determinant')
    horizon = P + 128
    modulus = 1 << horizon
    alpha = 0
    k = 0
    while k * (D + 1) + e(k) < horizon:
        exponent = k * D + e(k)
        alpha = (alpha + 2 ** (k + exponent) * pow(3, -exponent, modulus)) % modulus
        k += 1
    values = [(u * alpha + v) % modulus for u, v in rows]
    require(min((val(x, 2) if x else horizon for x in values)) == P, 'source frontier')
    out = dict(N=N, c=c, D=D, family=family, P=P, g=N - c, denominator_v3=D * N + e(N - c), index_bits=det.bit_length())
    if family == 'p2' and D == 40:
        short, transform = basis.lll(transform=True, gram='exact')
        require(transform * basis == short, 'short image transform')
        out['forms'] = [record(int(u), int(v), D, 4 * (N + 1) * (D + N + 1) + 1024) for u, v in short.tolist()]
        out['image_hnf'] = [[str(x) for x in row] for row in rows]
        out['short_transform'] = [[str(x) for x in row] for row in transform.tolist()]
        verify_forms(out)
        for raw, form in zip(short.tolist(), out['forms']):
            u, v = map(int, raw)
            content = gcd(u, v)
            require([u // content, v // content] == [int(form['U']), int(form['V'])], 'complete direction content')
    return out

def run():
    sys.set_int_max_str_digits(0)
    checks = []
    random = Random(142527)
    for i in range(4):
        es = [0]
        increment = 1 + i
        for k in range(250):
            es.append(es[-1] + increment)
            increment += random.randrange(1, 5)
        for N, c, D in ((3, 0, 2), (4, 1, 3), (6, 2, 4), (8, 6, 11), (10, 4, 5), (12, 10, 7)):
            out = image(lambda k: es[k], N, c, D, f'convex{i}')
            checks.append(out)
            pass
    for N in (8, 12, 16, 24):
        for c in sorted({0, N // 3, N // 2, 2 * N // 3, N - 2}):
            out = image(p2, N, c, 40, 'p2')
            checks.append(out)
            pass
    return checks
