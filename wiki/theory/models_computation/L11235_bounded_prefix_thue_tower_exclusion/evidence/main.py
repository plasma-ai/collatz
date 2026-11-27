"""Exact finite test of varying-tail Pade transport at an unchanged source.

The tower prefixes are two fixed 100-bit words in Fibonacci order. Each
fixture has its own finite CRT source; no infinite source is inferred.
Every transition is replayed without retaining a large endpoint array.
"""
import os
for key in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '1'
import json
import math
import sys
from fractions import Fraction as F
from functools import reduce
from pathlib import Path
import flint
from tools import Checker, evidence_parser


def need(condition, message):
    if not condition:
        raise ValueError(message)
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent
P, Q, R = (243, 128, 115)
BETA = F(Q, P)

def hval(cs, p=P, q=Q):
    """p^(len(cs)-1) * sum cs[i] (q/p)^i, exactly."""
    if not cs:
        return 0
    if len(cs) < 32:
        a, pp = (cs[-1], p)
        for x in reversed(cs[:-1]):
            a = q * a + x * pp
            pp *= p
        return a
    m = len(cs) // 2
    return pow(p, len(cs) - m) * hval(cs[:m], p, q) + pow(q, m) * hval(cs[m:], p, q)

def primitive(v):
    g = reduce(math.gcd, v, 0)
    return [x // g for x in v]

def pade(h, d):
    m = d // 2
    n = d + 1
    need(len(h) >= d + m + 1, 'len(h) >= d + m + 1')
    rows = [[h[k - j] for j in range(n)] for k in range(d + 1, d + m + 1)]
    if m:
        trans = flint.fmpz_mat(rows).transpose()
        hermite, change = trans.hnf(transform=True)
        basis = [[int(change[i, j]) for j in range(n)] for i in range(n) if not any((hermite[i, j] for j in range(m)))]
        reduced = flint.fmpz_mat(basis).lll()
        candidates = [[int(reduced[i, j]) for j in range(n)] for i in range(reduced.nrows())]
    else:
        candidates = [[1] + [0] * d]
    v = min(candidates, key=lambda w: (max(map(abs, w)), sum(map(abs, w))))
    need(any(v) and max(map(abs, v)) <= 2 * n, 'any(v) and max(map(abs, v)) <= 2 * n')
    need(all((sum((x * y for x, y in zip(row, v))) == 0 for row in rows)), 'all((sum((x * y for x, y in zip(row, v))) == 0 for row in rows))')
    u = [-sum((v[j] * h[k - j] for j in range(k + 1))) for k in range(d + 1)]
    a = next((i for i, x in enumerate(v) if x))
    need(not any(u[:a]), 'not any(u[:a])')
    u, v = (u[a:], v[a:])
    g = reduce(math.gcd, u + v, 0)
    u, v = ([x // g for x in u], [x // g for x in v])
    if v[0] < 0:
        u, v = ([-x for x in u], [-x for x in v])
    contact = d + m + 1 - a
    hh = 2 * n * n
    need(max(map(abs, u + v)) <= hh, 'max(map(abs, u + v)) <= hh')
    need(all(((u[k] if k < len(u) else 0) + sum((v[j] * h[k - j] for j in range(min(k, len(v) - 1) + 1))) == 0 for k in range(contact))), 'all(((u[k] if k < len(u) else 0) + sum((v[j] * h[k - j] for j in range(min(k, len(v) - 1) + 1))) == 0 for k in range(contact)))')
    return (u, v, a, contact, hh)

def morph(signs, level):
    tm = [(-1) ** i.bit_count() for i in range(1 << level)]
    return [x * y for x in signs for y in tm]

def v2(x):
    need(x, 'x')
    x = abs(x)
    return (x & -x).bit_length() - 1

def bits(x):
    return math.log2(abs(x))

def test(level, block_words, directive, d=200, empty_prefix=False, pair=None):
    k = 1 << level
    blocks = [block_words[directive[j]] for j in range(level + 4)]
    prefix = []
    for j in range(level):
        prefix += morph(blocks[j], j)
    if empty_prefix:
        prefix = []
    n = len(prefix)
    tail = []
    for j in range(level, len(blocks)):
        tail += morph(blocks[j], j - level)
    u, v, a, contact, hh = pade(tail, d) if pair is None else pair
    need(0 <= a <= d and contact == d + d // 2 + 1 - a, '0 <= a <= d and contact == d + d // 2 + 1 - a')
    need(hh == 2 * (d + 1) ** 2 and max(map(abs, u + v)) <= hh, 'hh == 2 * (d + 1) ** 2 and max(map(abs, u + v)) <= hh')
    need(max(map(abs, v)) <= 2 * (d + 1), 'max(map(abs, v)) <= 2 * (d + 1)')
    need(all(((u[k0] if k0 < len(u) else 0) + sum((v[j] * tail[k0 - j] for j in range(min(k0, len(v) - 1) + 1))) == 0 for k0 in range(contact))), 'all(((u[k0] if k0 < len(u) else 0) + sum((v[j] * tail[k0 - j] for j in range(min(k0, len(v) - 1) + 1))) == 0 for k0 in range(contact)))')
    degree = d - a
    need(len(u) == len(v) == degree + 1, 'len(u) == len(v) == degree + 1')
    z = BETA ** k
    need(hh * z / (1 - z) <= F(1, 4), 'hh * z / (1 - z) <= F(1, 4)')
    need(v[0] >= 1 and u[0] == -tail[0] * v[0], 'v[0] >= 1 and u[0] == -tail[0] * v[0]')
    up = hval(u, P ** k, Q ** k)
    vp = hval(v, P ** k, Q ** k)
    need(vp and F(abs(up), abs(vp)) <= F(5, 3), 'vp and F(abs(up), abs(vp)) <= F(5, 3)')
    qn = hval(prefix)
    prod = math.prod((P ** (1 << j) - Q ** (1 << j) for j in range(level)))
    degree_full = n + (degree + 1) * k - 1
    aa = -P ** (degree_full + 1 - degree * k) * vp
    cc = R * (Q ** n * prod * up - P ** k * vp * qn)
    need(abs(cc) < abs(aa), 'the real root is in (-1,1)')
    letters = prefix + morph(tail[:contact], level)
    count = n + contact * k
    need(len(letters) == count, 'len(letters) == count')
    ds = [(17 - h) // 2 for h in letters]
    mod = Q ** count
    t0 = hval(ds) * pow(P ** count, -1, mod) % mod
    need(t0 > 0, 't0 > 0')
    b0 = 230 * t0 - 17
    t = t0
    for digit in ds:
        x = P * t - digit
        need(x % Q == 0, 'x % Q == 0')
        t = x // Q
        need(t > 0, 't > 0')
    value = aa * b0 + cc
    need(value and v2(value) >= 7 * count, 'value and v2(value) >= 7 * count')
    ceiling = 716 * hh * (b0 + 1) * P ** degree_full
    need(abs(value) <= ceiling, 'abs(value) <= ceiling')
    original = 36 * t0 - 5
    ap, bp = (115 * aa, 269 * aa + 18 * cc)
    content = math.gcd(ap, bp)
    ap, bp = (ap // content, bp // content)
    ev = ap * original + bp
    precision = 7 * count + 1 - v2(content)
    need(content * ev == 18 * value and ev, 'content * ev == 18 * value and ev')
    need(v2(ev) >= precision, 'v2(ev) >= precision')
    need(18 * ceiling // content >= abs(ev), '18 * ceiling // content >= abs(ev)')
    record = {'level': level, 'K': k, 'prefix_length': n, 'd': d, 'removed_z_power': a, 'contact': contact, 'degree_full': degree_full, 'native_letters': count, 'pade_P0': u, 'pade_P1': v, 'uniform_H': str(hh), 'nonzero_root_guard': True, 'every_native_endpoint_replayed': True, 'raw_conductor': 7 * count, 'actual_raw_v2': v2(value), 'coefficient_bits': max(abs(aa).bit_length(), abs(cc).bit_length()), 'source_b_bits': b0.bit_length(), 'primitive_content_v2': v2(content), 'primitive_precision': precision, 'actual_primitive_v2': v2(ev), 'useful_gain_bits': 7 * count - degree_full * math.log2(P) - math.log2(716 * hh), 'source_lower_bound_checked': abs(value) >= 2 ** (7 * count)}
    return record

def thin_fixture():
    data = json.loads((HERE / 'assets/thin.json').read_text())
    d, c, a, H, B = (data[x] for x in ('d', 'c', 'a', 'H', 'B'))
    nu = d + 1
    need(B ** (nu - c) >= (3 * nu) ** c, 'general rectangular coefficient count')
    need((B + 1) ** nu > (2 * nu * B + 1) ** c, 'strict pigeonhole surplus')
    need(H == nu * B, 'full uniform coefficient ceiling')
    u, v, tail, prefix = (data[x] for x in ('P0', 'P1', 'h', 'prefix'))
    K, m, N = data['K'], len(prefix), d + c + 1 - a
    need(len(u) == len(v) == d - a + 1 and max(map(abs, u + v)) <= H, 'independent bounded pair certificate')
    need(v[0] != 0 and u[0] == -tail[0] * v[0], 'constant coefficient and common initial power')
    need(all((u[k] if k < len(u) else 0) + sum(v[j] * tail[k - j] for j in range(min(k, len(v) - 1) + 1)) == 0 for k in range(N)), 'thin rectangular contact')
    need((4 * H + 1) * Q ** K <= P ** K, 'thin uniform real guard')
    old_H = 2 * (2 * data['L'] + 1) ** 2
    need((4 * old_H + 1) * Q ** K > P ** K, 'specified quadratic uniform guard fails')
    ell = d - a
    up, vp = hval(u, P ** K, Q ** K), hval(v, P ** K, Q ** K)
    prod = math.prod(P ** (1 << j) - Q ** (1 << j) for j in range(data['level']))
    D = m + (ell + 1) * K - 1
    A = -P ** (D + 1 - ell * K) * vp
    C = R * (Q ** m * prod * up - P ** K * vp * hval(prefix))
    need(abs(C) < abs(A), 'thin pair real root')
    letters = prefix + morph(tail[:N], data['level'])
    T = len(letters)
    need(T == m + N * K and 7 * T - 8 * D >= 2 * data['L'] * K, 'all degree and prefix costs')
    ds = [(17 - sign) // 2 for sign in letters]
    modulus = Q ** T
    t0 = hval(ds) * pow(P ** T, -1, modulus) % modulus
    need(t0 > 0, 'positive finite original')
    t, middle = t0, None
    for j, digit in enumerate(ds):
        if j == m:
            middle = 230 * t - 17
        numerator = P * t - digit
        need(numerator % Q == 0, 'each thin native transition')
        t = numerator // Q
        need(t > 0, 'each thin endpoint is positive')
    b0 = 230 * t0 - 17
    value = A * b0 + C
    need(value != 0 and v2(value) >= 7 * T, 'complete thin conductor')
    ceiling = 716 * H * (b0 + 1) * P ** D
    need(abs(value) <= ceiling, 'complete thin magnitude')
    n0 = 36 * t0 - 5
    ap, bp = 115 * A, 269 * A + 18 * C
    content = math.gcd(ap, bp)
    ev = (ap // content) * n0 + bp // content
    need(content * ev == 18 * value, 'thin original chart and full content')
    need(v2(ev) >= 7 * T + 1 - v2(content) and abs(ev) <= 18 * ceiling // content, 'thin primitive conductor and magnitude')
    # The ternary guard uses the actual common degree bound, without padding.
    du = max(j for j, x in enumerate(u) if x)
    dv = max(j for j, x in enumerate(v) if x)
    actual = max(du, dv)
    need(du == actual and u[du] % 3 != 0, 'trimmed top numerator is a ternary unit')
    factor = P ** ((ell - actual) * K)
    need(A % factor == 0 and C % factor == 0, 'exact removable denominator factor')
    trimmed = (A // factor) * b0 + C // factor
    up2 = hval(u[:actual + 1], P ** K, Q ** K)
    vp2 = hval(v[:actual + 1], P ** K, Q ** K)
    need(trimmed == Q ** m * (R * prod * up2 - P ** K * middle * vp2), 'block endpoint formula at actual degree')
    need(trimmed % 3 != 0 and v2(trimmed) >= 7 * T, 'higher-scale ternary guard and binary conductor')
    return dict(T=T, D=D, H=H, primitive_precision=7 * T + 1 - v2(content),
                actual_degree=actual, top_numerator=u[du])


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    data = json.loads((HERE / 'assets/fixtures.json').read_text())
    for expected in data['records']:
        pair = (expected['pade_P0'], expected['pade_P1'], expected['removed_z_power'], expected['contact'], int(expected['uniform_H']))
        row = test(expected['level'], data['blocks'], data['directive'], pair=pair)
        keys = ('K', 'prefix_length', 'd', 'removed_z_power', 'contact', 'degree_full', 'native_letters', 'raw_conductor', 'actual_raw_v2', 'coefficient_bits', 'source_b_bits', 'primitive_content_v2', 'primitive_precision', 'actual_primitive_v2')
        check.check(f"K={row['K']}: complete source, root, conductor and primitive price", all((row[k] == expected[k] for k in keys)))
    row = test(4, [[1] * 100], [0] * 8, d=4, empty_prefix=True, pair=([-1, 0], [1, -1], 3, 4, 50))
    check.check('removed initial power and empty prefix retain distinct degree and contact', row['removed_z_power'] == 3 and row['degree_full'] == 31 and (row['native_letters'] == 64) and (row['raw_conductor'] == 448))
    for d in (1, 2, 3, 4):
        count = 0
        for mask in range(1 << d + d // 2):
            h = [1] + [1 if mask >> j & 1 else -1 for j in range(d + d // 2)]
            pade(h, d)
            count += 1
        check.check(f'd={d}: every sign tail up to complementation has a bounded Pade pair', count == 2 ** (d + d // 2))
    thin = thin_fixture()
    check.check('thin rectangle: 18536 native transitions, full prices and higher-scale ternary guard', thin['T'] == 18536 and thin['D'] == 15975 and thin['H'] == 4805 and thin['actual_degree'] == 959)
    return check.finish()
if __name__ == '__main__':
    raise SystemExit(main())
