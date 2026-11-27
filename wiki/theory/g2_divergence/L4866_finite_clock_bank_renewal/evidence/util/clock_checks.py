"""Exact finite checks; see the owning evidence page for scope."""

def need(condition, message):
    if not condition:
        raise ValueError(message)

from fractions import Fraction as F

def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2

def v2(x):
    return (x & -x).bit_length() - 1

def orbit(n):
    out = [n]
    while out[-1] != 1:
        out.append(T(out[-1]))
        if len(out) > 2000:
            raise RuntimeError(n)
    return out
rows = []
for m in range(1, 101):
    r = 1 + F(2, 7 * m)
    g = F(3, 2) * (r ** (m + 1) - 1)
    h = 3 * r * (r ** m - 1) / (r - 1)
    need(3 * r ** (m + 1) < 5 and g < 1 and (h < 4 * m), 'exact obligation: 3 * r ** (m + 1) < 5 and g < 1 and (h < 4 * m)')
for n in (27, 31, 97, 1819, 23547, 31435423):
    xo = orbit(n)
    yo = orbit((n - 1) // 2)
    first = (len(xo) - 1, len(yo) - 1)
    base = max(len(xo), len(yo))
    H = base + 64
    for o in (xo, yo):
        while len(o) <= H + 2:
            o.append(T(o[-1]))
    cuts = []
    for t in range(H):
        opts = []
        for offset in (0, 1):
            x = xo[t + offset]
            y = yo[t]
            delta = y - x
            if abs(delta) == 1 and (delta > 0 or x >= 3):
                opts.append(offset)
        if opts:
            cuts.append((t, opts[0]))
    need(len(cuts) > 5, 'exact obligation: len(cuts) > 5')
    checked = 0
    maxgap = 0
    for i, (t, offset) in enumerate(cuts):
        if t > base:
            break
        E = max((14 * (cuts[j + 1][0] - cuts[j][0]) - 2 * (cuts[j][0] - t) for j in range(i, len(cuts) - 1)))
        D = max((3 * v2(yo[u] + 1) - 2 * (u - t) for u in range(t, H)))
        need(D <= E + 8, 'exact obligation: D <= E + 8')
        checked += 1
    pre = [(t, d) for t, d in cuts if t <= base]
    if len(pre) > 1:
        maxgap = max((pre[i + 1][0] - pre[i][0] for i in range(len(pre) - 1)))
    rows.append(dict(n=n, cycle_clocks=first, cut_checks=checked, offsets_used=sorted({d for t, d in pre}), max_finite_gap=maxgap, first_cuts=pre[:12]))
nohit = []
for q in (4, 8, 16, 32, 64):
    x0 = 2 ** (3 * q) - 5
    y0 = x0 + 1
    xs = [x0]
    ys = [y0]
    for _ in range(3 * q + 10):
        xs.append(T(xs[-1]))
        ys.append(T(ys[-1]))
    gaps = []
    for t in range(2, 3 * q - 3):
        if all((abs(xs[t + d] - ys[t]) > 1 for d in (-2, -1, 0, 1, 2))):
            gaps.append(t)
    longest = 0
    cur = 0
    prev = None
    for t in gaps:
        cur = cur + 1 if prev is not None and t == prev + 1 else 1
        longest = max(longest, cur)
        prev = t
    nohit.append(dict(q=q, longest_gap_without_B1_with_offsets_minus2_to2=longest))
out = dict(exact_constant_checks=100, complete_ordinary_controls=rows, finite_clock_selector_test=nohit)
