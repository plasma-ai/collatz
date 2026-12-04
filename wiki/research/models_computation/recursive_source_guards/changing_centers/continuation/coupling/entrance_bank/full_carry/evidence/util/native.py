"""Native positive-pair transport and fixed-original replays."""
import math
from .common import A0,DA,FIXED,need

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
