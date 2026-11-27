"""Actual smaller-companion mergers after closed returns and odd shuttles.

Every finite case is constructed once at its original ternary entry and
replayed literally. Four closed returns, with any allowed intervening or
terminal common odd shuttles, have correction cost at most 47 and rank ratio
one half. This does not assert that an arbitrary exit reaches this grammar.
"""

from __future__ import annotations

from collections import Counter
from math import gcd

from codes.util.structured import wy
from codes.util.windows import wx

from .common import require
from .controls import rank, step, vp

C = 16679


def compose(blocks):
    A, B, D = (1, 0, 1)
    for kind, k in blocks:
        if kind == 'C':
            require(k >= 7, 'exit_bridge: k >= 7')
            a, b, d = (3**k, C * 2**k, 2 ** (k + 11))
        else:
            require(kind == 'O' and k >= 1, "exit_bridge: kind == 'O' and k >= 1")
            a, b, d = (3**k, -7 * (3**k - 2**k), 2**k)
        A, B, D = (a * A, a * B + b * D, d * D)
    return (A, B, D)


def source(blocks, terminal=2, entry_j=15):
    A, B, D = compose(blocks)
    mod2 = 4 * D
    z2 = (terminal * D - B) * pow(A, -1, mod2) % mod2
    m3, z3 = (3**entry_j, 3 ** (entry_j - 1) + 7)
    z = z2 + mod2 * ((z3 - z2) * pow(mod2, -1, m3) % m3)
    require(
        z > 8 and (A * z + B) % D == 0 and ((A * z + B) // D % 4 == terminal),
        'exit_bridge: z > 8 and (A * z + B) % D == 0 and ((A * z + B) // D % 4 == terminal)',
    )
    v = (z - 7) // 3 ** (entry_j - 1)
    require(
        v > 0 and gcd(v, 6) == 1 and (z == 3 ** (entry_j - 1) * v + 7),
        'exit_bridge: v > 0 and gcd(v, 6) == 1 and (z == 3 ** (entry_j - 1) * v + 7)',
    )
    return (z, 2**entry_j * v)


def replay(n, word):
    path = [n]
    for letter in word:
        require(
            letter == ('O' if n % 2 else 'E'),
            "exit_bridge: letter == ('O' if n % 2 else 'E')",
        )
        n = step(n)
        path.append(n)
    return path


def eblocks(word):
    return sum(
        (c == 'E' and (i == 0 or word[i - 1] != 'E') for i, c in enumerate(word))
    )


def run(blocks, entry_j=15):
    require(
        blocks and blocks[0][0] == 'C', "exit_bridge: blocks and blocks[0][0] == 'C'"
    )
    require(
        all((blocks[i - 1][0] == 'C' for i, b in enumerate(blocks) if b[0] == 'O')),
        "exit_bridge: all((blocks[i - 1][0] == 'C' for i, b in enumerate(blocks) if b[0] == 'O'))",
    )
    z0, R = source(blocks, entry_j=entry_j)
    z = z0
    upper, lower = ('O' * entry_j, 'O' * (entry_j - 1))
    returns = []
    for kind, k in blocks:
        xin, yin = (3 * z - 22, z - 8)
        if kind == 'C':
            require(
                vp(z) == k and (3 ** (k - 6) * (z // 2**k) - 1025) % 2048 == 0,
                'exit_bridge: vp(z) == k and (3 ** (k - 6) * (z // 2 ** k) - 1025) % 2048 == 0',
            )
            zu = (3**k * z + C * 2**k) // 2 ** (k + 11)
            w1, w2 = (wx(k), wy(k))
            require(
                vp(2048 * zu - C, 3) == k + vp(z, 3),
                'exit_bridge: vp(2048 * zu - C, 3) == k + vp(z, 3)',
            )
            require(vp(zu - 7, 3) == 1, 'exit_bridge: vp(zu - 7, 3) == 1')
        else:
            require(z % 2 and vp(z - 7) == k, 'exit_bridge: z % 2 and vp(z - 7) == k')
            zu = 7 + 3**k * ((z - 7) // 2**k)
            w1 = w2 = 'O' * k
            require(
                vp(zu - 7, 3) == k + vp(z - 7, 3),
                'exit_bridge: vp(zu - 7, 3) == k + vp(z - 7, 3)',
            )
            returns.append(
                {
                    'Z_exit': str(z),
                    'source_R': str(R),
                    'exit_center': vp(z),
                    'common_odd_length': k,
                    'next_center': vp(zu),
                    'exit_rank': str(rank(xin)),
                    'reentry_Z': str(zu),
                }
            )
        if kind == 'O' or k >= 19:
            require(zu > z, 'exit_bridge: zu > z')
        require(
            replay(xin, w1)[-1] == 3 * zu - 22,
            'exit_bridge: replay(xin, w1)[-1] == 3 * zu - 22',
        )
        require(
            replay(yin, w2)[-1] == zu - 8, 'exit_bridge: replay(yin, w2)[-1] == zu - 8'
        )
        upper += w1
        lower += w2
        z = zu
    require(z % 4 == 2, 'exit_bridge: z % 4 == 2')
    preupper = replay(R - 1, upper)
    prelower = replay(R // 2 - 1, lower)
    require(
        preupper[-1] == 3 * z - 22 and prelower[-1] == z - 8,
        'exit_bridge: preupper[-1] == 3 * z - 22 and prelower[-1] == z - 8',
    )
    if entry_j >= 15 and all((k >= 19 for kind, k in blocks if kind == 'C')):
        require(
            all(rank(n) >= R for n in preupper),
            'exit_bridge: all((rank(n) >= R for n in preupper))',
        )
    upper += 'EE'
    lower += 'EO'
    p1, p2 = (replay(R - 1, upper), replay(R // 2 - 1, lower))
    require(p1[-1] == p2[-1], 'exit_bridge: p1[-1] == p2[-1]')
    meeting = p1[-1]
    tail = vp(meeting)
    upper += 'E' * tail
    lower += 'E' * tail
    p1, p2 = (replay(R - 1, upper), replay(R // 2 - 1, lower))
    require(
        p1[-1] == p2[-1] and p1[-1] % 2, 'exit_bridge: p1[-1] == p2[-1] and p1[-1] % 2'
    )
    t = sum((kind == 'C' for kind, k in blocks))
    h = sum((kind == 'O' for kind, k in blocks))
    qx, qy = (eblocks(upper), eblocks(lower) - int(entry_j == 1))
    require(
        qx == 6 * t + 1 and qy == 4 * t + 1 + h + int(tail > 0) - int(entry_j == 1),
        'exit_bridge: qx == 6 * t + 1 and qy == 4 * t + 1 + h + int(tail > 0) - int(entry_j == 1)',
    )
    g = qx + qy
    require(
        g == 10 * t + 2 + h + int(tail > 0) - int(entry_j == 1),
        'exit_bridge: g == 10 * t + 2 + h + int(tail > 0) - int(entry_j == 1)',
    )
    paid = 9**g <= 2 ** (3 * g + 8)
    if t <= 4:
        require(g <= 47 and paid, 'exit_bridge: g <= 47 and paid')

    def state(n):
        n >>= vp(n)
        x = n + 1
        k = vp(x)
        x >>= k
        while x % 3 == 0:
            x //= 3
            k += 1
        return (k, x)

    def Q(s):
        j, v = s
        return state(3**j * v - 1)

    sx, sy = (state(R - 1), state(R // 2 - 1))
    qpathx, qpathy = ([sx], [sy])
    for _ in range(qx):
        sx = Q(sx)
        qpathx.append(sx)
    for _ in range(qy):
        sy = Q(sy)
        qpathy.append(sy)
    require(sx == sy == state(p1[-1]), 'exit_bridge: sx == sy == state(p1[-1])')
    correction = Counter(qpathx[:-1])
    correction.subtract(qpathy[:-1])
    exact_norm = sum(abs(a) for a in correction.values())
    common = set(qpathx) & set(qpathy)
    best = sum([qx, qy])
    best_pair = None
    for s in common:
        pair = [qpathx.index(s), qpathy.index(s)]
        if sum(pair) <= best:
            best = sum(pair)
            best_pair = pair
    require(rank(R // 2 - 1) <= R // 2, 'exit_bridge: rank(R // 2 - 1) <= R // 2')
    return {
        'blocks': blocks,
        'entry_j': entry_j,
        'Z0': str(z0),
        'R': str(R),
        'source_bits': R.bit_length(),
        'literal_clocks': [len(upper), len(lower)],
        'quotient_clocks': [qx, qy],
        'correction_cost_bound': g,
        'eighth_power_paid': paid,
        'exact_correction_norm': exact_norm,
        'least_meeting_clock_sum': best,
        'least_meeting_quotient_clocks': best_pair,
        'meeting_odd': str(p1[-1]),
        'meeting_rank': str(rank(p1[-1])),
        'merger_before_forward_rank_payment': all(rank(n) >= R for n in p1),
        'odd_exit_reentries': returns,
    }


def run_suite():
    require(
        9**47 < 2**149 and 9**48 > 2**152,
        'exit_bridge: 9 ** 47 < 2 ** 149 and 9 ** 48 > 2 ** 152',
    )
    rows = []
    patterns = [
        [('C', 19)],
        [('C', 19), ('O', 1)],
        [('C', 19), ('O', 1), ('C', 20)],
        [('C', 19), ('O', 7), ('C', 23), ('O', 2)],
        [
            ('C', 19),
            ('O', 3),
            ('C', 20),
            ('O', 8),
            ('C', 21),
            ('O', 2),
            ('C', 19),
            ('O', 11),
        ],
        [('C', 19)] * 5,
    ]
    for blocks in patterns:
        row = run(blocks)
        rows.append(row)
    tested = 0
    for k in range(19, 25):
        for s in range(1, 13):
            for ell in (19, 20, 23, 31):
                run([('C', k), ('O', s), ('C', ell)])
                tested += 1
    entry_rows = []
    for j in (1, 2, 3, 8, 16, 31):
        row = run([('C', 19), ('O', 3), ('C', 23), ('O', 7)], entry_j=j)
        entry_rows.append(row)
    periodic_rows = []
    for k in (19, 23, 31):
        for s in (0, 1, 7):
            for p in (1, 2, 5, 20, 40):
                block = [('C', k)] + ([('O', s)] if s else [])
                row = run(block * p)
                A, B, D = compose(block)
                z0, R = (int(row['Z0']), int(row['R']))
                invariant = (A - D) * z0 + B
                require(
                    3 ** (k + s) == A and 2 ** (k + s + 11) == D,
                    'exit_bridge: A == 3 ** (k + s) and D == 2 ** (k + s + 11)',
                )
                require(0 < B < 100 * (A - D), 'exit_bridge: 0 < B < 100 * (A - D)')
                require(
                    invariant > 0 and invariant % D**p == 0,
                    'exit_bridge: invariant > 0 and invariant % D ** p == 0',
                )
                require(
                    invariant < A * (z0 + 100),
                    'exit_bridge: invariant < A * (z0 + 100)',
                )
                require(z0 + 100 < 8 * R * R, 'exit_bridge: z0 + 100 < 8 * R * R')
                g = row['correction_cost_bound']
                require(
                    3 * (g - 22) < 4 * (R.bit_length() - 1),
                    'exit_bridge: 3 * (g - 22) < 4 * (R.bit_length() - 1)',
                )
                periodic_rows.append(
                    {
                        'k': k,
                        's': s,
                        'copies': p,
                        'R_bits': R.bit_length(),
                        'g': g,
                        'exact_correction_norm': row['exact_correction_norm'],
                        'reserve_v2': vp(invariant),
                        'required_reserve': p * (k + s + 11),
                    }
                )
    controls = []
    for a, b in [(3, -1), (5, 1)]:
        y = 2
        x = 3 * y + 2
        xx = step(step(x, a, b), a, b)
        yy = step(step(y, a, b), a, b)
        require(xx != yy, 'exit_bridge: xx != yy')
        controls.append({'a': a, 'b': b, 'X': x, 'Y': y, 'two_step_outputs': [xx, yy]})
    return {
        'witnesses': rows,
        'entry_tests': entry_rows,
        'finite_domain_cases': tested,
        'periodic_paid_tests': periodic_rows,
        'largest_paid_cost': 47,
        'controls': controls,
    }
