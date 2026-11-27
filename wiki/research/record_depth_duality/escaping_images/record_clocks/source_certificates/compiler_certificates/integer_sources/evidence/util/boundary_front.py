"""Exact finite-row Pascal comparison through time 512 and control cycles.

The comparison is not native: its first nonlinear row failure is checked.
The generating-function proof, not these finite profiles, gives its growth rate.
"""

from math import comb


def need(ok, why):
    if not ok:
        raise ArithmeticError(why)


def A(k):
    return (k + 4) // 8


def phase_times(cap):
    out, u = [], 0
    for m in range(3, cap + 1):
        while 9**u < 8 ** (u + m):
            u += 1
        if u >= cap:
            break
        need(u == 0 or 9 ** (u - 1) < 8 ** (u - 1 + m), "exact first boundary crossing")
        out.append((u, m))
    return out


def check(cap=512):
    times = phase_times(cap)
    width = times[-1][1] + 2
    forcing = {u: m for u, m in times}
    rows = [[1] + [0] * (width - 1)]
    mismatch = None
    for n in range(cap):
        old = rows[-1]
        new = [old[m] + (old[m + 1] if m + 1 < width else 0) + int(forcing.get(n) == m) for m in range(width)]
        rows.append(new)
        need(new[-1] == 0, "finite zero upper boundary")
        k = new[0]
        for m in range(width):
            if mismatch is None and k != new[m]:
                mismatch = dict(n=n + 1, m=m, bottom=new[0], prescribed_row=new[m], iterated_rounding=k)
            k = A(k)
    for n in (64, 128, 256, 512):
        if n > cap:
            continue
        bottom = 1 + sum(comb(n - 1 - u, m) for u, m in times if n - 1 - u >= m)
        need(bottom == rows[n][0], "exact Pascal kernel for moving injections")
    cycles = []
    for a, b, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x, path = start, []
        while x not in path:
            path.append(x)
            x = (a * x + b) // 2 if x % 2 else x // 2
        need(x == start and all(y > 0 for y in path), "complete native control cycle retained")
        cycles.append(dict(a=a, b=b, start=start, path=path))
    need(mismatch == dict(n=54, m=3, bottom=1, prescribed_row=1, iterated_rounding=0),
         'comparison system fails exact native row coherence')
