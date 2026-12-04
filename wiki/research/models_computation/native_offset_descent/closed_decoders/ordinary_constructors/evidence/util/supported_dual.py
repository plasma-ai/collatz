"""First test of removing K from the dual-pairing state.

Finite box of denominators supported on 2 and 3; failure is only scoped
to this box.  Tests complete exact type and full affine production bound."""

from .checks import require


def run():
    from fractions import Fraction as F
    from math import gcd
    from collections import Counter

    P = (1, 2, 1, 2, 2)
    Q = (1, 2, 1, 2, 1, 2, 2)
    U = P * 2 + Q
    V = P + Q
    DU = 5077565
    NU = 595002959
    DV = -7153
    NV = 1662005
    cross = 12694994583552
    require(cross == 2**15 * 3**18, "cross == 2 ** 15 * 3 ** 18")
    cp = F(NU, DU)
    cq = F(NV, DV)

    def af(w):
        a, b = (F(1), F(0))
        for e in w:
            a, b = (3 * a / 2**e, (3 * b + 1) / 2**e)
        return (a, b)

    def co(f, g):
        return (g[0] * f[0], g[0] * f[1] + g[1])

    def at(v, n, E):
        start = v
        w = []
        if v % 2 == 0 or v % 3 == 0:
            return None
        for _ in range(n):
            z = 3 * v + DU
            if z <= 0:
                return None
            e = (z & -z).bit_length() - 1
            if not e:
                return None
            v = z >> e
            w.append(e)
        if v == start and sum(w) == E:
            return tuple(w)
        return None

    stats = Counter()
    safe = []
    near = []
    limit = 10000000
    for i in range(16):
        for j in range(19):
            m = 2**i * 3**j
            if m > limit:
                continue
            kmax = int((cp - F(319, 13)) * m / (7153 * cp + NV))
            for k in range(1, kmax + 1):
                if gcd(k, m) != 1:
                    continue
                stats["states"] += 1
                h = (F(m - 7153 * k, m), -F(NV * k, m))
                v = NU - k * (cross // m)
                require(F(v, DU) == h[0] * cp + h[1], "F(v, DU) == h[0] * cp + h[1]")
                w = at(v, 34, 54)
                if w is None:
                    continue
                stats["exact loops"] += 1
                require(
                    co(h, af(w)) == co(af(U * 2), h), "co(h, af(w)) == co(af(U * 2), h)"
                )
                require(co(h, af(V)) == co(af(V), h), "co(h, af(V)) == co(af(V), h)")
                aa, bb = h
                pr = []
                for e in w:
                    aa, bb = (3 * aa, 3 * bb + 1)
                    pr.append((aa, bb))
                    aa, bb = (aa / 2**e, bb / 2**e)
                bad = sum(
                    (
                        aa > F(16, 3) or (aa == F(16, 3) and bb >= F(-4, 3))
                        for aa, bb in pr
                    )
                )
                row = (h, w, bad)
                if bad:
                    stats["leading failures"] += 1
                    near.append(row)
                    continue
                threshold = max(
                    [F(0)]
                    + [
                        (bb + F(4, 3)) / (F(16, 3) - aa)
                        for aa, bb in pr
                        if aa < F(16, 3)
                    ]
                )
                safe.append((h, w, threshold))
    require(
        stats == {"states": 1885, "exact loops": 104, "leading failures": 104}
        and safe == [],
        "stats == {'states': 1885, 'exact loops': 104, 'leading failures': 104} and safe == []",
    )
