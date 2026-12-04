"""Finite profile/packet tests, with exact fixed-point control witnesses.

The ball-profile bounds have outward-rounded binary64 arithmetic. Packet
optimizations are diagnostics, not retained exact support certificates.
No unknown tail is set to zero. Fixed-point Green intervals terminate only
on an actual visit to 1 and include the complete 1,2 tail.
"""
from __future__ import annotations

import csv
import json
from array import array
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import floor, inf, isqrt, log, nextafter
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)


def check(ok, why):
    if not ok:
        raise AssertionError(why)


S = 10**30


def root4(n):
    return isqrt(isqrt(n))


al = root4(S**4 // 2)
au = al + 1
bl = root4(3 * S**4 // 2)
bu = bl + 1


def cdiv(x, y):
    return -(-x // y)


g1 = (S * S * (S + bl) // (S * S - al * bl), cdiv(S * S * (S + bu), S * S - au * bu))


def step(x, p=3, c=1):
    return (p * x + c) // 2 if x & 1 else x // 2


@lru_cache(maxsize=None)
def green(x):
    path = []
    y = x
    while y != 1:
        check(len(path) < 20000, ('unresolved trajectory', x, y))
        path.append(y)
        y = step(y)
    lo, hi = g1
    for z in reversed(path):
        wl, wu = (bl, bu) if z & 1 else (al, au)
        lo, hi = (S + wl * lo // S, S + cdiv(wu * hi, S))
    return (lo, hi, len(path), max([x] + path))


def display(x):
    return [x[0] / S, x[1] / S]


for l, u, target in (
    (0.8408964152537145, 0.8408964152537146, F(1, 2)),
    (1.1066819197003215, 1.1066819197003217, F(3, 2)),
):
    check(
        F.from_float(nextafter(l, -inf)) ** 4
        < target
        < F.from_float(nextafter(u, inf)) ** 4,
        'mathematical obligation',
    )
g = array('d')
with (OUT / 'green.bin').open('rb') as f:
    g.fromfile(f, 2 * (1 << 21))
for x in (1, 2, 13, 20, 27, 31, 637281, 2097151, *range(1, 2097152, 19997)):
    lo, hi, _, _ = green(x)
    check(
        F.from_float(g[2 * x]) <= F(lo, S) <= F(hi, S) <= F.from_float(g[2 * x + 1]), x
    )
balls = {}
for row in csv.DictReader((OUT / 'balls.csv').open()):
    K, j = (int(row['K']), int(row['j']))
    balls[K, j] = {
        k: int(v) if k in ('argmax_upper', 'allodd_residue', 'modulus') else float(v)
        for k, v in row.items()
        if k not in ('K', 'j')
    }
a, b = (2 ** (-0.25), 1.5**0.25)
panel = []
for rho, theta in (
    (1.7, 0.48),
    (2.0, 0.75),
    (2.2, 0.85),
    (2.27, 0.88),
    (2.9, 0.5),
    (2.95, 0.8),
):
    rows = []
    for K in (9, 12, 15, 18, 20):
        jj = min(13, floor(theta * K * log(2) / log(3)))
        vals = [(balls[K, j]['max_upper'] / 2**K * rho**j, j) for j in range(jj + 1)]
        value, j = max(vals)
        rows.append(
            {
                'K': K,
                'cap': jj,
                'max_required_C': value,
                'j_at_max': j,
                'cap_C': balls[K, jj]['max_upper'] / 2**K * rho**jj,
                'maximizer': balls[K, jj]['argmax_upper'],
                'allodd_residue': balls[K, jj]['allodd_residue'],
            }
        )
    panel.append({'rho': rho, 'theta': theta, 'rows': rows})


def ceil(x):
    return cdiv(x.numerator, x.denominator)


def kind(x):
    if x % 4 == 0:
        return 'E0'
    if not x & 1:
        return 'E2'
    M = (x + 1 & -(x + 1)).bit_length() - 1
    return 'C' if 3**M * (x + 1 >> M) % 4 == 1 else 'R'


def groups(N):
    sel = defaultdict(list)
    for x in range(ceil(N - 1), ceil(2 * N - 1)):
        if kind(x) != 'R':
            continue
        M = (x + 1 & -(x + 1)).bit_length() - 1
        v = x + 1 >> M
        sel[M].append((3**M * v - 1) // 2)
    out = {}
    for M, A in sel.items():
        NM = (F(3, 2) ** M * N + 1) / 2
        lo, hi = (ceil(NM - 1), ceil(2 * NM - 1))
        O = list(range(lo + (lo % 2 == 0), hi, 2))
        check(set(A) <= set(O), 'mathematical obligation')
        out[M] = (A, O, (b / 2) ** M * (1 + (2 / 3) ** M / float(N)))
    return out


beta = {'E0': 70, 'E2': 95, 'C': 95, 'R': 129}


def price_key(y, mode):
    if mode == 'actual':
        return (('singleton', y), g[2 * y + 1] if y < 1 << 21 else green(y)[1] / S)
    if y <= 1024:
        return (('base', y), g[2 * y + 1] if y in (1, 2) else 256.0)
    K = y.bit_length() - 1
    if mode == 'old':
        return ((K, kind(y)), beta[kind(y)] * (2**K + 1))
    if K > 20:
        return (('unmeasured', K, kind(y)), beta[kind(y)] * (2**K + 1))
    j = 0 if mode == 'whole' else floor(float(mode) * K * log(2) / log(3))
    return ((K, j, y % 3**j), balls[K, j]['max_upper'])


def packet(N=615):
    data = groups(F(N))
    xs = sorted(set((x for A, O, w in data.values() for x in O)))
    rows = {x: [x, 0.0, 1.0, 0] for x in xs}
    out = []
    geom = []
    for h in range(113):
        if h in (12, 16, 20, 24, 28, 32, 40, 48, 56, 64, 72, 80, 88, 96, 104, 112):
            for mode in ('old', 'whole', '.48', '.75', '.88', 'tree', 'actual'):
                terms = []
                upper = 0
                positive_nonbase = 0
                for M, (A, O, q) in data.items():
                    D0 = sum((rows[x][1] for x in O))
                    A0 = q * 3**M * sum((rows[x][1] for x in A))
                    den = defaultdict(float)
                    num = defaultdict(float)
                    for x in O:
                        den[rows[x][0]] += rows[x][2]
                    for x in A:
                        num[rows[x][0]] += q * 3**M * rows[x][2]
                    kp = {
                        y: price_key(y, '.88' if mode == 'tree' else mode) for y in den
                    }

                    def support(eta):
                        if mode == 'tree':
                            answer = A0 - eta * D0
                            remain = {}
                            other = defaultdict(float)
                            prices = {}
                            coords = sorted(
                                ((num[y] - eta * d, y) for y, d in den.items()),
                                reverse=True,
                            )
                            for c, y in coords:
                                if c <= 0:
                                    continue
                                K = y.bit_length() - 1
                                if y <= 1024 or K > 20:
                                    key, p = kp[y]
                                    other[key] = max(other[key], c)
                                    prices[key] = p
                                    continue
                                D = floor(0.88 * K * log(2) / log(3))
                                keys = [(K, j, y % 3**j) for j in range(D + 1)]
                                for key in keys:
                                    if key not in remain:
                                        remain[key] = balls[K, key[1]]['max_upper']
                                mass = min((remain[key] for key in keys))
                                answer += c * mass
                                for key in keys:
                                    remain[key] -= mass
                            return answer + sum(
                                (other[key] * prices[key] for key in other)
                            )
                        mx = defaultdict(float)
                        prices = {}
                        for y, d in den.items():
                            k, p = kp[y]
                            prices[k] = p
                            mx[k] = max(mx[k], num[y] - eta * d)
                        return (
                            A0 - eta * D0 + sum((prices[k] * v for k, v in mx.items()))
                        )

                    lo = 0.0
                    hi = q * 3**M
                    for _ in range(55):
                        mid = (lo + hi) / 2
                        if support(mid) > 0:
                            lo = mid
                        else:
                            hi = mid
                    upper += hi
                    pos = [y for y in den if y > 1024 and num[y] - hi * den[y] > 1e-12]
                    positive_nonbase += len(pos)
                    terms.append(
                        {'M': M, 'eta': hi, 'positive_nonbase_count': len(pos)}
                    )
                out.append(
                    {
                        'N': N,
                        'h': h,
                        'mode': mode,
                        'allowance_sum': upper,
                        'positive_nonbase_count': positive_nonbase,
                        'terms': terms,
                    }
                )
            for M, (A, O, q) in data.items():
                byword = defaultdict(list)
                for x in A:
                    y = x
                    code = 0
                    o = 0
                    for t in range(h):
                        parity = y & 1
                        code |= parity << t
                        o += parity
                        y = step(y)
                    byword[code].append((y, o))
                for vals in byword.values():
                    o = vals[0][1]
                    mod = 3 ** (M + o)
                    check(
                        len({y % mod for y, oo in vals}) == 1, 'mathematical obligation'
                    )
                geom.append(
                    {
                        'M': M,
                        'h': h,
                        'words': len(byword),
                        'selected_count': len(A),
                        'largest_same_word_group': max(map(len, byword.values())),
                    }
                )
        if h < 112:
            for row in rows.values():
                y, p, w, o = row
                row[1] += w
                row[2] *= b if y & 1 else a
                row[3] += y & 1
                row[0] = step(y)
    return (out, geom)


family = []
for M in range(1, 42, 2):
    x = 2**M - 1
    y = (3**M - 1) // 2
    gx = green(x)
    gy = green(y)
    z = x
    for _ in range(M + 1):
        z = step(z)
    check(z == y and kind(x) == 'R', 'mathematical obligation')
    rhs = sum((b**t for t in range(M + 1))) + a * b**M * (gy[0] / S)
    check(abs(gx[0] / S - rhs) < 1e-10 * max(1, rhs), 'mathematical obligation')
    family.append(
        {
            'M': M,
            'x': x,
            'y': y,
            'g_y': display(gy),
            'ratio_to_2_over_b_power': gy[1] / S / (2 / b) ** M,
            'first_hit_1': gy[2],
            'peak': gy[3],
        }
    )
controls = []
for x in (13, 20, 27, 31, 63728127, 81809, 319804831):
    gx = green(x)
    controls.append(
        {
            'x': x,
            'class': kind(x),
            'g': display(gx),
            'first_hit_1': gx[2],
            'peak': gx[3],
        }
    )
check(step(step(step(5, 3, -1), 3, -1), 3, -1) == 5, 'mathematical obligation')
check(F(3**2, 2**3) == F(9, 8) > 1, 'mathematical obligation')
check((2 ** (-0.25) + (5 / 2) ** 0.25) / 2 > 1, 'mathematical obligation')
packets, geometry = packet()
result = {
    'profile': panel,
    'packets': packets,
    'geometry': geometry,
    'allodd_family': family,
    'controls': controls,
    'rho_threshold': 3 * b / 2 / (1 - a / 2),
    'max_proposed_rho': 3**0.75,
    'uncapped_transfer_at_max_proposed_rho': a / 2 + 1.5 * b / 3**0.75,
    'minus_cycle_multiplier': '9/8',
    'five_free_quarter_moment': (2 ** (-0.25) + (5 / 2) ** 0.25) / 2,
    'scope': 'Finite tests; the packet optimization is floating; no uniform input is proved.',
}
(OUT / 'panel.json').write_text(json.dumps(result, indent=2) + '\n')
print(
    json.dumps(
        {
            k: v
            for k, v in result.items()
            if k not in ('packets', 'geometry', 'allodd_family')
        },
        indent=2,
    )
)
for row in packets:
    print(json.dumps({k: v for k, v in row.items() if k != 'terms'}))
