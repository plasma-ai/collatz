"""Exact leading-height tests for both neutral-anchor choices.

Every computation is rational.  A finite threshold is distinguished from
a failing leading coefficient; no rational witness is called ordinary."""

from .checks import require


def run():
    from fractions import Fraction as F
    from collections import Counter

    P = (1, 2, 1, 2, 2)
    Q = (1, 2, 1, 2, 1, 2, 2)

    def af(w):
        a, b = (F(1), F(0))
        for e in w:
            a, b = (3 * a / 2**e, (3 * b + 1) / 2**e)
        return (a, b)

    def co(f, g):
        return (g[0] * f[0], g[0] * f[1] + g[1])

    def productions(w, h):
        a, b = h
        out = []
        for e in w:
            a, b = (3 * a, 3 * b + 1)
            out.append((a, b))
            a, b = (a / 2**e, b / 2**e)
        return out

    def native(y, n, E):
        start = y
        w = []
        for _ in range(n):
            v = 3 * y + 1
            if not v:
                return None
            e = (abs(v.numerator) & -abs(v.numerator)).bit_length() - 1
            if e < 1:
                return None
            y = v / 2**e
            w.append(e)
        if y == start and sum(w) == E:
            return tuple(w)
        return None

    a, _ = af(P)
    b, _ = af(Q)
    c = F(319, 13)
    cq = -F(3767, 139)
    d = F(729, 208)
    C = F(1684, 13)
    stats = Counter()
    safe = []
    for u in range(1, 4151, 2):
        if u % 3 == 0:
            continue
        lam = F(44341 + 13 * u, 93312)
        tw = native(-F(u, 139), 14, 22)
        if tw is None:
            continue
        H = (lam, (1 - lam) * c)
        require(co(H, af(tw)) == co(af(Q * 2), H), "co(H, af(tw)) == co(af(Q * 2), H)")
        pr = productions(tw, (lam, c))
        bound = (F(16, 3) * b * b, F(16, 3) * (b + 1) * d + C)
        bad = [
            i
            for i, (aa, bb) in enumerate(pr)
            if aa > bound[0] or (aa == bound[0] and bb >= bound[1])
        ]
        if bad:
            stats["leading failure"] += 1
            continue
        threshold = max(
            [F(0)]
            + [(bb - bound[1]) / (bound[0] - aa) for aa, bb in pr if aa < bound[0]]
        )
        safe.append((u, lam, tw, threshold))
    require(
        stats == {"leading failure": 76} and safe == [],
        "stats == {'leading failure': 76} and safe == []",
    )
    stats = Counter()
    safe = []
    for v in range(1, 319, 2):
        if v % 3 == 0:
            continue
        lam = F(139 * v + 48971, 93312)
        require(0 < lam < 1, "0 < lam < 1")
        tw = native(F(v, 13), 10, 16)
        if tw is None:
            continue
        H = (lam, (1 - lam) * cq)
        require(co(H, af(tw)) == co(af(P * 2), H), "co(H, af(tw)) == co(af(P * 2), H)")
        require(co(H, af(Q)) == co(af(Q), H), "co(H, af(Q)) == co(af(Q), H)")
        pr = productions(tw, H)
        bound = (F(16, 3), F(-4, 3))
        bad = [
            i
            for i, (aa, bb) in enumerate(pr)
            if aa > bound[0] or (aa == bound[0] and bb >= bound[1])
        ]
        if bad:
            stats["leading failure"] += 1
            continue
        threshold = max(
            [F(0)]
            + [(bb - bound[1]) / (bound[0] - aa) for aa, bb in pr if aa < bound[0]]
        )
        safe.append((v, lam, tw, threshold, H))
    require(
        stats == {"leading failure": 6} and safe == [],
        "stats == {'leading failure': 6} and safe == []",
    )
    for r in range(6):
        lam = (b * a ** (r + 1) + 1) / (a * (b * a**r + 1))
        S = Q + P * (r + 1) + (1, 2)
        H = (lam, (1 - lam) * c)
        require(
            co(H, af(S)) == co(af(Q + P * r + Q), H),
            "co(H, af(S)) == co(af(Q + P * r + Q), H)",
        )
        if r >= 1:
            require(b * lam > b * b * a**r, "separated-Q leading coefficient fails")

    def max_closed(w):
        aa, bb = af(w)
        require(aa < 1, "aa < 1")
        x = bb / (1 - aa)
        prods = []
        for e in w:
            prods.append(3 * x + 1)
            x = (3 * x + 1) / 2**e
        return max(prods)

    source = Q + P + Q + P * 2
    target = Q + P * 2 + (1, 2) + P * 2
    ms, mt = (max_closed(source), max_closed(target))
    require(mt == ms, "mt == ms")
    source = sum((Q + P + Q + P * k for k in (2, 2, 1)), ())
    target = sum((Q + P * 2 + (1, 2) + P * k for k in (2, 2, 1)), ())
    ms, mt = (max_closed(source), max_closed(target))
    require(mt > ms, "mt > ms")
    require(
        ms
        == F(
            159208112496123429427176971942841862031356,
            30850002954640544008749537869623167415,
        ),
        "ms == F(159208112496123429427176971942841862031356, 30850002954640544008749537869623167415)",
    )
    require(
        mt
        == F(
            160587812213521733092043909692690390550524,
            30850002954640544008749537869623167415,
        ),
        "mt == F(160587812213521733092043909692690390550524, 30850002954640544008749537869623167415)",
    )
