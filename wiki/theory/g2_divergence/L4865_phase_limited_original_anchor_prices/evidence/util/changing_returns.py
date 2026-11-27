"""Exact finite checks; see the owning evidence page for scope."""

def need(condition, message):
    if not condition:
        raise ValueError(message)

from fractions import Fraction as F
from functools import lru_cache
E, C, G = ('000111110', '110', '0101000')

def T(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2

def U(q):
    return E + C * q + G

def source(w):
    a, c = (1, 0)
    for i, e in enumerate(w):
        if e == '1':
            a *= 3
            c = 3 * c + 2 ** i
    m = 2 ** len(w)
    return -c * pow(a, -1, m) % m or m

@lru_cache(None)
def anchor(a, kappa):
    p, d = ((3 ** a - kappa) // 2, 3 ** a)
    while d > 1:
        if p & 1:
            p, d = ((p + d // 3) // 2, d // 3)
        else:
            p //= 2
    return p
rows = []
for pattern in ('thue_morse', 'increasing'):
    for blocks in (1, 2, 4, 8, 16):
        qs = [29 + (j.bit_count() % 2 if pattern == 'thue_morse' else j) for j in range(blocks)]
        phase_count = 1 + sum((a != b for a, b in zip(qs, qs[1:])))
        for r in (5, 10):
            for exit_loops in (0, 29, 64):
                for common in (0, 2, 6):
                    for val in (1, 8, 64, 256):
                        prefix = '1' * r + '011000' + ''.join((U(q) for q in qs)) + E + C * exit_loops + '111' + '1' * common + '0'
                        for family in ('minus', 'plus_two'):
                            tail = '01' + '1' * val + '0' if family == 'minus' else '001' + '01' * val + '1'
                            w = prefix + tail
                            n = source(w)
                            x, y, sx, sy = (T(n), (n - 1) // 2, 1, 0)
                            floor = x >= n
                            for e in w[1:]:
                                need(x % 2 == int(e), 'exact obligation: x % 2 == int(e)')
                                sx += x % 2
                                sy += y % 2
                                x, y = (T(x), T(y))
                                floor &= x >= n
                            a = sx - sy
                            kappa = -1 if family == 'minus' else 7
                            need(a == (val + 1 if family == 'minus' else val + 3), "exact obligation: a == (val + 1 if family == 'minus' else val + 3)")
                            need(2 * x - 3 ** a * (2 * y - 1) == kappa, 'exact obligation: 2 * x - 3 ** a * (2 * y - 1) == kappa')
                            m = anchor(a, kappa)
                            rows.append(dict(pattern=pattern, blocks=blocks, return_phase_count=phase_count, r=r, exit_loops=exit_loops, common=common, val=val, family=family, n_bits=n.bit_length(), a=a, M=m, floor=floor, paid=m < n, exponent_bound=2 ** (2 * a) <= (n + 1) ** 3))
conjugation_checks = 0
for a in (F(1, 8), F(3, 4), F(9, 16)):
    for b in (F(0), F(1, 8), F(7, 16)):
        for lam in (F(3, 2), F(9, 8), F(27, 16)):
            for c in (F(1), F(5), F(31, 11)):
                cp = (b + c) / a
                for x in (1, 27, 23547):
                    need(a * (lam * x + (lam - 1) * cp) + b == lam * (a * x + b) + (lam - 1) * c, 'exact obligation: a * (lam * x + (lam - 1) * cp) + b == lam * (a * x + b) + (lam - 1) * c')
                    conjugation_checks += 1
need(9 * F(1) + 8 * F(-9, 8) == 0, 'exact obligation: 9 * F(1) + 8 * F(-9, 8) == 0')
need(all((z > 0 for z in (F(2), F(3), F(15, 8)))), 'exact obligation: all((z > 0 for z in (F(2), F(3), F(15, 8))))')
out = dict(cases=rows, conjugation_checks=conjugation_checks, zero_group_centers=['2', '3', '15/8'], summary=dict(cases=len(rows), failures=sum((not x['paid'] for x in rows)), exponent_failures=sum((not x['exponent_bound'] for x in rows)), cases_with_floor=sum((x['floor'] for x in rows)), largest_source_bits=max((x['n_bits'] for x in rows)), largest_return_phase_count=max((x['return_phase_count'] for x in rows))))
need(len(rows) == 1440 and all(r['paid'] and r['exponent_bound'] for r in rows), 'retained changing-return observations')
