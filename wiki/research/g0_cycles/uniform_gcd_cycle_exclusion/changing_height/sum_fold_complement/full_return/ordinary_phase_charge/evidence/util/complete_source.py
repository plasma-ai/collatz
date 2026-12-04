"""Rebuild the specified source through the full literal cycle formula."""

from fractions import Fraction as Q
from itertools import combinations
from math import lcm

from return_balance import need, primitive, source, v2


def one(H, k, gamma, rev):
    beta = gamma * k
    n, t, B = len(gamma), len(beta), 1 << H
    literal, signs, xs, ys, D, M = source(beta, rev, H)
    need(primitive(gamma) and primitive(literal), "original primitive words")
    den = D * M
    rational = [
        (Q(x, den), Q(y, den)) if sign > 0 else (Q(y, den), Q(x, den))
        for x, y, sign in zip(xs, ys, signs)
    ]
    f = lcm(*(z.denominator for pair in rational for z in pair))
    need(f > 0 and f % 2, "positive odd saturated forcing")
    physical = [[f * z for z in pair] for pair in rational]
    need(all(z.denominator == 1 and z > 0 and int(z) % 2
             for pair in physical for z in pair), "all positive odd phases")
    S = [int(l + B * s) for l, s in physical]
    W = [int(l - B * s) for l, s in physical]
    for i, a in enumerate(beta):
        j = (i + 1) % t
        eps = -1 if i in rev else 1
        need((1 << a) * S[j] == 3 * S[i] + f * (B + 1), "complete sum")
        need((1 << a) * W[j] == eps * (3 * W[i] - f * (B - 1)),
             "complete difference")
        l, s = map(int, physical[i])
        el, es = (a + H, a - H) if i in rev else (a, a)
        need(v2(3 * l + f) == el and v2(3 * s + f) == es,
             "each exact physical exponent")
        out = ((3 * s + f) // (1 << es), (3 * l + f) // (1 << el)) if i in rev else (
            (3 * l + f) // (1 << el), (3 * s + f) // (1 << es))
        need(out == tuple(physical[j]), "literal physical transition")
        need(S[j] == S[(j + n) % t], "actual repeated sum")
    pairs = []
    for u, v in combinations(range(k), 2):
        differ = [i for i in range(t)
                  if ((i + u*n) % t in rev) != ((i + v*n) % t in rev)]
        need(differ and len(differ) % 2 == 0, "nonempty even group partition")
        cuts = []
        for ix, end in enumerate(differ):
            start = (differ[ix-1] + 1) % t
            length = (end - start) % t + 1
            A = sum(beta[(start + j) % t] for j in range(length))
            next_length = (differ[(ix+1) % len(differ)] - end) % t or t
            Anext = sum(beta[(end + 1 + j) % t] for j in range(next_length))
            delta = W[(start + u*n) % t] - W[(start + v*n) % t]
            mean = (W[(end + u*n) % t] + W[(end + v*n) % t]) // 2
            need(v2(delta) == A + 1, "exact actual pair spacing")
            need(v2(3*mean - f*(B-1)) == beta[end] + Anext,
                 "doubled terminal clock")
            cuts.append(dict(start=start, end=end, N=length, A=A, Anext=Anext))
        pairs.append(dict(rows=[u, v], cuts=cuts))
    return dict(H=H, k=k, gamma=gamma, rev=sorted(rev), f=f, rank=2*t,
                S=list(map(str, S)), W=W, pairs=pairs)
