"""Exact odd-next cofactors on ideal local phase columns; no orbit assertion."""

from fractions import Fraction as F
from flint import fmpz_mat
from util.completion_phase import phase, jumps, value, require


def select(m):
    H, left, right = F(81), F(6, 5), F(21, 10)
    events = jumps(H, left, right, m + 1)
    bs = [H * left] + sorted(events) + [H * right]
    pivots, ys = {}, []
    for a, b in zip(bs, bs[1:]):
        y = (a + b) / 2
        v = 1 + sum((value(H, y, s) % 2) << (s + 1) for s in range(m + 1))
        w = v
        while w:
            p = w.bit_length() - 1
            if p in pivots:
                w ^= pivots[p]
            else:
                pivots[p] = w
                ys.append(y)
                break
        if len(ys) == m + 2:
            break
    require(len(ys) == m + 2, 'independent parity columns')
    profiles = []
    for s in range(m + 2):
        k, ratio = phase(s)
        profiles.append([k if ratio * y / H < 3 else k - 1 for y in ys])
    omega = [max(row) for row in profiles]
    rows = [
        [3 ** (omega[s] - b) * value(H, y, s) for b, y in zip(profiles[s], ys)]
        for s in range(m + 2)
    ]
    delta = [
        [
            2 * v - 3 ** (omega[s + 1] - omega[s]) * u
            for u, v in zip(rows[s], rows[s + 1])
        ]
        for s in range(m + 1)
    ]
    earlier = [[1] * len(ys)] + delta[:m]
    gamma = [
        (-1) ** j * int(fmpz_mat([r[:j] + r[j + 1 :] for r in earlier]).det())
        for j in range(len(ys))
    ]
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    require(all(dot(gamma, row) == 0 for row in earlier), 'exact old equations')
    require(dot(gamma, delta[m]) % 2, 'odd next defect')
    N = dot(gamma, rows[0])
    require(N % 2**m == 0 and N // 2**m % 2, 'exact nonzero initial valuation')
    norm = sum(map(abs, gamma))
    require(norm * max(rows[0]) >= abs(N) >= 2**m, 'charged value lower bound')
    return dict(
        m=m,
        H=str(H),
        phases=[str(y / H) for y in ys],
        gamma=gamma,
        N0=N,
        next_defect=dot(gamma, delta[m]),
        l1=norm,
    )
