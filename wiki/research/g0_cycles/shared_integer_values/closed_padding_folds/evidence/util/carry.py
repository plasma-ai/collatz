"""Complete carry bounds and closed-path test for the 35 centered templates."""
from fractions import Fraction as F
from .shared import P, comp, decode, words, cycle_from_word, require

def residues(pads):
    k, e, C = comp(*map(P, pads))
    D = 2 ** e - 3 ** k
    x = F(C, D)
    out = []
    for a in pads:
        z = (x + 1) / 6
        require(z.denominator % 43, 'exact retained arithmetic obligation')
        out.append(z.numerator * pow(z.denominator, -1, 43) % 43)
        l, b, c = P(a)
        x = (3 ** l * x + c) / 2 ** b
    require(x == F(C, D), 'exact retained arithmetic obligation')
    return out

def states(r, b, ceiling, lower=-152):
    lower += lower % 2
    return [t for t in range(lower, ceiling + 1, 2) if (t + b * r) % 43 == 0]

def complete_intervals(pads, c0, templates):
    k, e, C = comp(*map(P, pads))
    D = 2 ** e - 3 ** k
    lo = comp(*[(P(a)[0], P(a)[1], min((c for c, _ in templates[a]))) for a in pads])[2]
    hi = comp(*[(P(a)[0], P(a)[1], max((c for c, _ in templates[a]))) for a in pads])[2]
    x, yl, yh = (F(C, D), F(lo, D), F(hi, D))
    alpha = F(c0 + 175, 258)
    intervals = []
    for a in pads:
        lower = 43 * (yl - alpha * (x + 1) + 1)
        upper = 43 * (yh - alpha * (x + 1) + 1)
        intervals.append((-(-lower.numerator // lower.denominator), upper.numerator // upper.denominator))
        l, B, cc = P(a)
        x = (3 ** l * x + cc) / 2 ** B
        yl = (3 ** l * yl + min((c for c, _ in templates[a]))) / 2 ** B
        yh = (3 ** l * yh + max((c for c, _ in templates[a]))) / 2 ** B
    return intervals

def build(pads, rs, c0, ceiling, templates):
    b = c0 + 175
    intervals = complete_intervals(pads, c0, templates) if ceiling is None else [(-152, ceiling)] * len(pads)
    ss = [states(r, b, hi, lo) for r, (lo, hi) in zip(rs, intervals)]
    edges = []
    for i, a in enumerate(pads):
        l, B, _ = P(a)
        j = (i + 1) % len(pads)
        targets = {t: z for z, t in enumerate(ss[j])}
        base = 81 * 3 ** a + (c0 - 81) * 2 ** a
        links = [[] for _ in ss[i]]
        for z, t in enumerate(ss[i]):
            for c, w in templates[a]:
                num = 3 ** l * t + 43 * (c - base)
                if num % 2 ** B:
                    continue
                tt = num // 2 ** B
                if tt in targets:
                    links[z].append((targets[tt], w))
        edges.append(links)
    reach = [1 << i for i in range(len(ss[0]))]
    for i, links in enumerate(edges):
        nxt = [0] * len(ss[(i + 1) % len(ss)])
        for u, vs in enumerate(links):
            for v, _ in vs:
                nxt[v] |= reach[u]
        reach = nxt
    loops = [j for j, mask in enumerate(reach) if mask & 1 << j]
    if not loops:
        return None
    root = loops[0]
    reachable = {root}
    pred = []
    for links in edges:
        nxt = {}
        for u in reachable:
            for v, w in links[u]:
                nxt.setdefault(v, (u, w))
        pred.append(nxt)
        reachable = set(nxt)
    require(root in reachable, 'exact retained arithmetic obligation')
    state = root
    target = []
    path = [root]
    for i in range(len(pads) - 1, -1, -1):
        state, w = pred[i][state]
        target.append(w)
        path.append(state)
    target.reverse()
    path.reverse()
    require(path[0] == path[-1], 'exact retained arithmetic obligation')
    ts = [ss[i][path[i]] for i in range(len(pads))]
    word = [e for w in target for e in w]
    k, E, C = comp(*map(P, pads))
    D = 2 ** E - 3 ** k
    x = F(C, D)
    ys = cycle_from_word(word)
    pos = 0
    alpha = F(b, 258)
    for i, a in enumerate(pads):
        require(ys[pos] == alpha * (x + 1) - 1 + F(ts[i], 43), 'exact retained arithmetic obligation')
        l, B, cc = P(a)
        x = (3 ** l * x + cc) / 2 ** B
        pos += a + 4
    return dict(base_numerator=c0, alpha=str(alpha), carries=ts, target_word=word, target_denominator=str(ys[0].denominator), target_minimum=str(min(ys)), target_anchors_positive=True, ceiling=ceiling, complete_intervals=intervals if ceiling is None else None)
