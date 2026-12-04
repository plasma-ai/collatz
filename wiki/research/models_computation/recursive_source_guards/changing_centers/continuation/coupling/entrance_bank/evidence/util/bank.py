"""Exact native transport and the four specified entrance prices.

These prices enumerate four head formulas, never every head reaching a
terminal donor. Large original exponents occur only in modular powers.
"""
import math
from tools import Checker

CHECKER = Checker(quiet=True)
A0, DA = 121033243190, 125524238436
FIXED = 326211293769454532

def need(name, condition):
    if not CHECKER.check(name, condition):
        raise ValueError(name)


def native(x, a=3, sign=1):
    return (a * x + sign) // 2 if x & 1 else x // 2

def rel(e, g, b, a=3, sign=1):
    u, v = (a ** max(-e, 0), a ** max(e, 0))
    if not g & 1:
        return (e, a * g // 2) if b else (e, (g + sign * (u - v)) // 2)
    if b:
        return (e - 1, (g + sign * u) // 2) if e >= 1 else (e - 1, a * (g + sign * u) // 2)
    return (e + 1, (g - sign * v) // 2) if e <= -1 else (e + 1, a * (g - sign * v) // 2)

def initial(d, c):
    return (d, 9 * 3 ** d + 1 - c) if d >= 0 else (d, 9 + (1 - c) * 3 ** (-d))

def priced(A, d, c):
    """Exact canonical price for the specified -5-cycle entrance head.

    Other possible entrance words are not enumerated by this function.
    """
    B, N = (A + d, 3 * (A - 2) // 2)
    if c == 1:
        return B >= 1 and B <= N - 1
    if c == 10:
        h, K = (1, 3 * (B - 2) // 2 + 2) if B % 2 == 0 else (3, 3 * (B - 3) // 2 + 2)
    elif c == 5:
        h, K = (1, 3 * B // 2) if B % 2 == 0 else (3, 3 * (B - 1) // 2)
    elif c == 7:
        h, K = (1, 3 * (B - 1) // 2 + 1) if B % 2 else (3, 3 * (B - 2) // 2 + 1)
    else:
        raise ValueError(c)
    need('K > 3', K > 3)
    r = 0
    if h == 1 and K % 2 == 0:
        q, r = (K - 2, 1)
        while q % 3 == 0:
            q, r = (q // 3, r + 1)
    D = K - N
    shift = max(0, -D - r)
    coefficient = 3 ** 23 * h * (1 << D + r + shift) - 3 ** r * (1 << 36 + shift)
    constant = (4 * 3 ** (r + 23) - 4 * 3 ** 23 * 2 ** r - 17 * 2 ** 30 * 3 ** r) * (1 << shift)
    need('coefficient != 0', coefficient != 0)
    need('N > abs(constant).bit_length()', N > abs(constant).bit_length())
    return coefficient < 0

def source(j, limit):
    A = A0 + DA * j
    x = (pow(3, A, 1 << limit + 64) - 10) % (1 << limit + 64)
    bits, rows = ([], [])
    C, o = (-10, 0)
    for t in range(limit + 1):
        need('x != 0', x != 0)
        q = (x & -x).bit_length() - 1
        need('q < limit + 64 - t', q < limit + 64 - t)
        J = C + (1 << t + q)
        need('J != 0', J != 0)
        r, z = (0, abs(J))
        while z % 3 == 0:
            r, z = (r + 1, z // 3)
        need('r < A + o', r < A + o)
        rows.append((o, q, r))
        if t == limit:
            break
        b = x & 1
        bits.append(b)
        if b:
            C, o = (3 * C + (1 << t), o + 1)
        x = native(x)
    return (A, bits, rows)

def bank_scan(j, limit, shapes=(1, 5, 7, 10)):
    A, bits, rows = source(j, limit)
    lo, hi = (sum(bits) - limit - 1, sum(bits) + 1)
    st = {}
    for c in shapes:
        for d in range(lo, hi + 1):
            if priced(A, d, c):
                st.setdefault(initial(d, c), (d, c))
    p3 = [1]
    for _ in range(limit + 4):
        p3.append(3 * p3[-1])
    compact, danger, sizes, hit = ([], [], [], None)
    for t in range(limit + 1):
        for state in ((1, 0), (-1, 0)):
            if state in st:
                compact.append((t, *state, st[state]))
        for state in ((1, -1), (-1, 1)):
            if state in st:
                danger.append((t, *state, st[state], bits[t] if t < limit else None))
        if (0, 0) in st:
            hit = (t, st[0, 0])
            break
        if t == limit:
            break
        if t in (0, 50, 200, 1000, 3000, 6000):
            sizes.append((t, len(st)))
        nxt, b, rem = ({}, bits[t], limit - t)
        for (e, g), key in st.items():
            if abs(e) > rem + 1:
                continue
            u, v = (p3[max(-e, 0)], p3[max(e, 0)])
            if not g & 1:
                s = (e, 3 * g // 2) if b else (e, (g + u - v) // 2)
            elif b:
                s = (e - 1, (g + u) // 2) if e >= 1 else (e - 1, 3 * (g + u) // 2)
            else:
                s = (e + 1, (g - v) // 2) if e <= -1 else (e + 1, 3 * (g - v) // 2)
            nxt.setdefault(s, key)
        st = nxt
    ev = sorted(set([0] + [r[0] for r in danger] + [limit if hit is None else hit[0]]))
    worst = None
    for a, b in zip(ev, ev[1:]):
        o = rows[b][0] - rows[a][0]
        drop = b - a - o * math.log2(3)
        if worst is None or drop > worst['drop_bits']:
            worst = dict(start=a, end=b, odd=o, length=b - a, drop_bits=drop, contracts=3 ** o < 1 << b - a)
    N = 3 * (A - 2) // 2
    rank_bound = all((19 * ((A - 1 - r) // 12) - (t + q) >= N for t, (_, q, r) in enumerate(rows)))
    closed = None
    if worst['end'] - worst['start'] > 2:
        a, b = (worst['start'] + 1, worst['end'] - 1)
        oc = rows[b][0] - rows[a][0]
        need('not any((a <= event[0] <= b for event in danger))', not any((a <= event[0] <= b for event in danger)))
        closed = dict(start=a, end=b, odd=oc, length=b - a, drop_bits=b - a - oc * math.log2(3), contracts=3 ** oc < 1 << b - a)
    return dict(j=j, A=A, limit=limit, shapes=shapes, interval=(lo, hi), hit=hit, compact=compact, danger=danger, trunks=sizes, worst_danger_free=worst, closed_danger_free_window=closed, rank_above_original=rank_bound)

def algebra():
    count = 0
    controls = {}
    for a, sign in ((3, 1), (3, -1), (5, 1)):
        for x in range(1, 17):
            for z in range(1, 17):
                for e in range(-3, 4):
                    u, v = (a ** max(-e, 0), a ** max(e, 0))
                    g = u * ((a - 2) * z + sign) - v * ((a - 2) * x + sign)
                    en, gn = rel(e, g, x & 1, a, sign)
                    un, vn = (a ** max(-en, 0), a ** max(en, 0))
                    actual = un * ((a - 2) * native(z, a, sign) + sign) - vn * ((a - 2) * native(x, a, sign) + sign)
                    need('actual == gn', actual == gn)
                    count += 1
        if (a, sign) != (3, 1):
            cycles = {}
            for start in (1, 5, 17) if sign == -1 else (1, 13, 17):
                values, x = ([], start)
                while x not in values:
                    values.append(x)
                    x = native(x, a, sign)
                    need('len(values) < 1000', len(values) < 1000)
                need('x == start', x == start)
                cycles[start] = values
            controls[f'{a},{sign}'] = cycles
    A, bits, rows = source(FIXED, 121)
    st = initial(13, 1)
    fixed = {}
    for t in range(122):
        if t in (63, 64, 65, 66, 107, 113, 119, 120, 121):
            fixed[t] = st
        if t < 121:
            st = rel(*st, bits[t])
    need('fixed[63] == (1, 0) and fixed[64] == (1, 0)', fixed[63] == (1, 0) and fixed[64] == (1, 0))
    need('fixed[65] == (1, -1) and fixed[66] == (2, -6)', fixed[65] == (1, -1) and fixed[66] == (2, -6))
    need('fixed[119] == (1, 0) and fixed[121] == (0, 0)', fixed[119] == (1, 0) and fixed[121] == (0, 0))
    os, qs, rs = rows[64]
    ranks = []
    for t in (66, 107, 113, 119, 121):
        o, q, r = rows[t]
        alpha, beta = (o - os - r + rs, -(t - 64) - (q - qs) + r - rs)
        ranks.append(dict(t=t, log3_coefficient=alpha, power2=beta, main_rank_bits=alpha * math.log2(3) + beta, multiplier_bits=(o - os) * math.log2(3) - (t - 64)))
    return dict(native_checks=count, controls=controls, fixed=fixed, rank_changes=ranks)
