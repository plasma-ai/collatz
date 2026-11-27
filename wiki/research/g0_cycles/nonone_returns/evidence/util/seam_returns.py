"""Exact B/H/R/C identities and ordinary native source-conditioned fixtures."""

from __future__ import annotations

from fractions import Fraction as F

from .closed_arithmetic import T_word
from .extension_support import require
from .mixed_returns import P0, V0, fixture, identity


def run():
    p = F(17, 2187)
    bB = F(1190, 243)
    bR = F(13556, 2187)
    B10 = [2, 1, 3, 1, 1, 1, 2, 2, 1, 5]
    B20 = [1, 3, 1, 1, 1, 4, 2, 2, 1, 5, 1]
    H8U = [5, 1, 1, 1, 2, 1, 2, 1, 1, 1, 1, 1, 2, 1, 2, 5, 2, 1, 1, 1]
    H9U = [3, 1, 1, 1, 1, 1, 3, 2, 1, 1, 1, 1, 1, 2, 1, 2, 5, 2, 1, 1, 1]
    require((len(H8U), sum(H8U)) == (20, 33), '(len(H8U), sum(H8U)) == (20, 33)')
    require((len(H9U), sum(H9U)) == (21, 33), '(len(H9U), sum(H9U)) == (21, 33)')
    pV = F(17, 2048)
    bV = F(20067, 2048)
    identity([1] * 4, H8U, F(68, 3**8), 1, pV, bV)
    identity([1] * 4, H9U, F(68, 3**9), 1, pV, bV)
    identity([1] * 3, [3, 1], pV, bV, p, bR)
    identity([1] * 3, [3, 3], pV, bV, p / 4, bR / 4)
    identity([1], [1, 3, 1], p, bR, p, bR)
    identity([1], [1, 3, 3], p, bR, p / 4, bR / 4)
    base = [1, 1] + [0] * 3 + [2]
    Qentry = [5, 1, 1, 1, 5, 4, 2, 1, 3, 3, 2]
    Bentry = [1, 1, 3, 1, 2, 2, 4, 1, 1, 1, 2, 1]
    start = P0 + base + [2, 0] * 2
    start_v = V0 + Qentry + Bentry
    checks = 0
    records = []
    for s, cmin, alpha, m, hu in [(1, 4, B10, 8, H8U), (2, 5, B20, 9, H9U)]:
        for c in range(cmin, cmin + 9):
            toH = alpha + [2] * (2 * c - (8 if s == 1 else 9))
            identity([s] + [0] * c, toH, p, bB, F(68, 3**m), 1)
            toR = toH + hu + [3, 1]
            suffix = [s] + [0] * c + [1] * 7
            identity(suffix, toR, p, bB, p, bR)
            for after in (1, 2):
                labs = start + suffix + [after, 0, 1, 2]
                for lift in (0, 1, 3):
                    ws = fixture(labs, lift)
                    y = 34 * ws[0] + 3
                    y, ev = T_word(y, len(start_v))
                    require(
                        ev == start_v and y == p * ws[len(start)] + bB,
                        'ev == start_v and y == p * ws[len(start)] + bB',
                    )
                    y, ev = T_word(y, len(toR))
                    require(
                        ev == toR and y == p * ws[len(start) + len(suffix)] + bR,
                        'ev == toR and y == p * ws[len(start) + len(suffix)] + bR',
                    )
                    checks += 1
            records.append(dict(s=s, c=c, source=suffix, target=toR))
    rzero = [1, 1, 4, 3, 1, 1, 3]
    for c in range(5, 14):
        v = [1, 3, 3] + rzero + [2] * (2 * c - 9)
        identity([1] + [0] * c, v, p, bR, F(68, 3**9), 1)
        identity([1] + [0] * c + [1] * 7, v + H9U + [3, 1], p, bR, p, bR)
        checks += 1
    R20 = [3, 2, 1, 1, 2, 1, 1, 2, 2, 2, 1, 2, 8, 1, 1, 1, 1, 1, 2, 3]
    pC = F(68, 3**11)
    bC = F(44369, 3**9)
    identity([2, 0] * 4, R20, p, bR, pC, bC)
    identity([2, 0], [1, 1, 1, 1, 1, 5], pC, bC, pC, bC)
    czero = [1, 2, 1, 5, 4, 3, 1, 1, 1, 1, 4]
    identity([0] * 6, czero, pC, bC, F(68, 3**12), 1)
    for n in range(4, 10):
        br = B10 + H8U + [3, 1]
        suffix = [1] + [0] * 4 + [1] * 7 + [2, 0] * n + [1, 1]
        vs = br + R20 + [1, 1, 1, 1, 1, 5] * (n - 4)
        ws = fixture(start + suffix, 1)
        y = p * ws[len(start)] + bB
        y, ev = T_word(y, len(vs))
        require(ev == vs, 'ev == vs')
        require(
            y == pC * ws[len(start) + len(suffix) - 2] + bC,
            'y == pC * ws[len(start) + len(suffix) - 2] + bC',
        )
        checks += 1
    for m, k, a in [(8, 20, 33), (9, 21, 33)]:
        require((k - m) % 3 == 0, '(k - m) % 3 == 0')
        r = (k - m) // 3
        require(a - (5 * r + 1) == 12, 'a - (5 * r + 1) == 12')
        for t in range(20):
            require(
                a + 5 * t - (5 * (r + t) + 1) == 12,
                'a + 5 * t - (5 * (r + t) + 1) == 12',
            )
