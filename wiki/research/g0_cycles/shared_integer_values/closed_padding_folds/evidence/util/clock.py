"""Complete carry test with a specified finite set of dyadic clocks."""
from fractions import Fraction as F
from .shared import P, comp, decode, words, cycle_from_word, require

def test(pads, c0, clocks, dictionary):
    k, E, C = comp(*map(P, pads))
    D = 2 ** E - 3 ** k
    low, high = ({}, {})
    for a in set(pads):
        vals = [eff for n in clocks for nn in clocks for eff, _ in dictionary[a, n, nn]]
        low[a], high[a] = (min(vals), max(vals))
    lo = comp(*[(P(a)[0], P(a)[1], low[a]) for a in pads])[2]
    hi = comp(*[(P(a)[0], P(a)[1], high[a]) for a in pads])[2]
    x, yl, yh = (F(C, D), F(lo, D), F(hi, D))
    b = c0 + 175
    alpha = F(b, 258)
    ss, xx = ([], [])
    for a in pads:
        xx.append(x)
        H = alpha * (x + 1) - 1
        tl, th = (43 * (yl - H), 43 * (yh - H))
        imin = -(-tl.numerator // tl.denominator)
        imax = th.numerator // th.denominator
        z = (x + 1) / 6
        r = -b * z.numerator * pow(z.denominator, -1, 43) % 43
        F43 = 43 * H
        choices = []
        for n in clocks:
            modulus = 2 ** (n + 1)
            two = (43 * 2 ** n - F43.numerator * pow(F43.denominator, -1, modulus)) % modulus
            t = imin + (r - imin) % 43
            while t <= imax:
                if t % modulus == two:
                    choices.append((n, t))
                t += 43
        ss.append(choices)
        l, B, cc = P(a)
        x = (3 ** l * x + cc) / 2 ** B
        yl = (3 ** l * yl + low[a]) / 2 ** B
        yh = (3 ** l * yh + high[a]) / 2 ** B
    edges = []
    for i, a in enumerate(pads):
        l, B, _ = P(a)
        base = 81 * 3 ** a + (c0 - 81) * 2 ** a
        dest = {v: j for j, v in enumerate(ss[(i + 1) % len(pads)])}
        links = [[] for _ in ss[i]]
        for j, (n, t) in enumerate(ss[i]):
            for nn in clocks:
                for eff, w in dictionary[a, n, nn]:
                    num = 3 ** l * t + 43 * (eff - base)
                    if num % 2 ** B:
                        continue
                    tt = num // 2 ** B
                    to = dest.get((nn, tt))
                    if to is not None:
                        links[j].append((to, w))
        edges.append(links)
    reach = [1 << j for j in range(len(ss[0]))]
    for i, links in enumerate(edges):
        nxt = [0] * len(ss[(i + 1) % len(pads)])
        for j, dest in enumerate(links):
            for to, _ in dest:
                nxt[to] |= reach[j]
        reach = nxt
    loops = [j for j, mask in enumerate(reach) if mask & 1 << j]
    if not loops:
        return (None, max(map(len, ss)))
    root = loops[0]
    alive = {root}
    pred = []
    for links in edges:
        nxt = {}
        for j in alive:
            for to, w in links[j]:
                nxt.setdefault(to, (j, w))
        pred.append(nxt)
        alive = set(nxt)
    pos, targets, path = (root, [], [root])
    for i in range(len(pads) - 1, -1, -1):
        pos, w = pred[i][pos]
        targets.append(w)
        path.append(pos)
    targets.reverse()
    path.reverse()
    target = [v for w in targets for v in w]
    ys = cycle_from_word(target)
    pos = 0
    for i, a in enumerate(pads):
        n, t = ss[i][path[i]]
        require(ys[pos] == (alpha * (xx[i] + 1) - 1 + F(t, 43)) / 2 ** n, 'exact retained arithmetic obligation')
        require((xx[0].denominator * ys[pos]).denominator == 1, 'exact retained arithmetic obligation')
        pos += a + 4
    return (dict(c0=c0, alpha=str(alpha), states=[ss[i][path[i]] for i in range(len(pads))], target=target, denominator=str(ys[0].denominator)), max(map(len, ss)))
