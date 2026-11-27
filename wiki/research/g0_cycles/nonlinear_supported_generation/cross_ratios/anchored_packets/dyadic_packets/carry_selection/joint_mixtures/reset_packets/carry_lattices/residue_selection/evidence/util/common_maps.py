"""Exhaust the 330 by 126 same-clock pairs, with eventual peak guards."""

from collections import Counter
from math import lcm

from arithmetic import BLOCKS, Q, carry, comps, decode, det, prefix, require, strip


def eventual(u, v, lam, mu, peak):
    c, d = prefix(u)[peak]
    bound = Q(17)
    for a, b in prefix(v):
        slope, intercept = c - a * lam, d - a * mu - b
        if slope < 0 or (slope == 0 and intercept <= 0):
            return None
        if slope > 0:
            bound = max(bound, -intercept / slope)
    return bound


def enumerate_maps():
    u, v, w = BLOCKS
    for source, peak in ((u, len(u)), (v, 0), (w, len(w))):
        c, d = prefix(source)[peak]
        require(all(c - a >= 0 and 17 * (c - a) + d - b >= 0
                    for a, b in prefix(source)), "actual source block maximum")
    cu, du, cv, dv = carry(u), det(u), carry(v), det(v)
    x = cu * dv - cv * du
    require(x != 0, "distinct source fixed points")
    us = [(s, carry(s)) for s in comps(len(u), sum(u))]
    vs = [(s, carry(s)) for s in comps(len(v), sum(v))]
    require((len(us), len(vs)) == (330, 126), "complete composition domains")
    records = []
    for ut, a in us:
        for vt, b in vs:
            lam = Q(a * dv - b * du, x)
            if not 0 < lam <= 1:
                continue
            mu = (a - lam * cu) / du
            bu = eventual(u, ut, lam, mu, len(u))
            bv = eventual(v, vt, lam, mu, 0)
            if bu is None or bv is None:
                continue
            c = lam * carry(w) + mu * det(w)
            if c.denominator != 1:
                continue
            wt = decode(int(c), len(w), sum(w))
            if wt is None:
                continue
            bw = eventual(w, wt, lam, mu, len(w))
            if bw is None:
                continue
            q = lcm(lam.denominator, mu.denominator)
            records.append(dict(H=[str(lam), str(mu)], q=q, oddpart=strip(q),
                                targets=[ut, vt, wt],
                                strict_floors=list(map(str, (bu, bv, bw)))))
    require(len(records) == 707, "complete eventual panel")
    require(Counter(r["oddpart"] for r in records)
            == {25: 86, 175: 483, 7: 18, 5: 32, 35: 88}, "denominator parts")
    paid = set()
    for row in records:
        a, b = map(Q, row["H"])
        q = row["q"]
        aa, bb = int(q * a), int(q * b)
        for modulus, prime, required_residue in ((25, 5, 4), (7, 7, 6)):
            if q % modulus == 0:
                require(all(r % prime == required_residue for r in range(modulus)
                            if (aa * r + bb) % modulus == 0), "local source root")
        if row["oddpart"] == 5:
            require(int(q * a) % 5 != 0, "primitive payment coefficient")
            paid.add(-int(q * b) * pow(int(q * a), -1, 5) % 5)
        # The joint residue 52 modulo175 cannot pay the odd denominator part.
        require(strip((a * 52 + b).denominator) != 1, "joint unpaid residue")
    require(paid == {0, 1, 3, 4}, "prime-five residues")
    return records
