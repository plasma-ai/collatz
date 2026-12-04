"""Unequal splitting removes the even-run restriction of power pairing.

All h>=2 and 1<=i<h have the same symbolic proof.  The finite checks
below reconstruct its affine identity and exact height, not coverage."""

from .checks import require


def run():
    from fractions import Fraction as F
    from math import gcd
    import random

    P = (1, 2, 1, 2, 2)
    Q = (1, 2, 1, 2, 1, 2, 2)
    A = (1, 2)
    p = 2187
    q = 2048
    a = F(243, 256)
    b = F(p, q)
    c = F(319, 13)
    d = F(729, 208)
    C = F(1684, 13)

    def af(w, base=3):
        sl, of = (F(1), F(0))
        for e in w:
            sl, of = (base * sl / 2**e, (base * of + 1) / 2**e)
        return (sl, of)

    def co(f, g):
        return (g[0] * f[0], g[0] * f[1] + g[1])

    def K(h):
        return (p**h - q**h) // (p - q)

    def closed(w):
        sl, of = af(w)
        if sl >= 1:
            return None
        x = of / (1 - sl)
        xs = []
        for e in w:
            xs.append(x)
            x = (3 * x + 1) / 2**e
        require(x == xs[0], "x == xs[0]")
        return xs

    rng = random.Random(1357)
    checks = 0
    for h in range(2, 9):
        for i in range(1, h):
            r = h - i
            t = F(q**i * K(r), K(h))
            lam = 1 + (1 - a) * t / a
            mu = a * lam
            H = (lam, (1 - lam) * c)
            S = Q * i + P + Q * (r - 1) + A
            require(1 < lam < 1 / a and a < mu < 1, "1 < lam < 1 / a and a < mu < 1")
            require(
                len(S) == 7 * h and sum(S) == 11 * h,
                "len(S) == 7 * h and sum(S) == 11 * h",
            )
            require(
                co(H, af(S)) == co(af(Q * h), H), "co(H, af(S)) == co(af(Q * h), H)"
            )
            require(co(H, af(P)) == co(af(P), H), "co(H, af(P)) == co(af(P), H)")
            require(
                co(H, af(P, 5)) != co(af(P, 5), H), "co(H, af(P, 5)) != co(af(P, 5), H)"
            )
            require(
                all((243 * K(h) % v.denominator == 0 for v in H)),
                "all((243 * K(h) % v.denominator == 0 for v in H))",
            )
            require(gcd(K(h), K(r)) == K(gcd(h, r)), "gcd(K(h), K(r)) == K(gcd(h, r))")
            Di = d * (b**i - 1) / (b - 1)
            Dr = d * (b**r - 1) / (b - 1)
            require(a * b**r > 1, "a * b ** r > 1")
            require((a * b**r - 1) * Di + Dr > 0, "(a * b ** r - 1) * Di + Dr > 0")
            found = 0
            for _ in range(300):
                rs = [rng.randint(h, 4 * h) for _ in range(rng.randint(1, 5))]
                sw = sum((Q * h + P * k for k in rs), ())
                tw = sum((S + P * k for k in rs), ())
                xs = closed(sw)
                if xs is None:
                    continue
                ys = closed(tw)
                require(
                    ys is not None and ys[0] == H[0] * xs[0] + H[1],
                    "ys is not None and ys[0] == H[0] * xs[0] + H[1]",
                )
                ms = max((3 * x + 1 for x in xs))
                mt = max((3 * y + 1 for y in ys))
                require(mt == C + mu * (ms - C) < ms, "mt == C + mu * (ms - C) < ms")
                checks += 1
                found += 1
                if found == 5:
                    break
            require(found == 5, "found == 5")
    K2, K3 = (K(2), K(3))
    require(
        (K2, K3) == (4235, 13456249) and gcd(K2, K3) == 1,
        "(K2, K3) == (4235, 13456249) and gcd(K2, K3) == 1",
    )
    sw = Q * 6 + P * 8
    D = 2 ** sum(sw) - 3 ** len(sw)
    require(
        D > 0 and gcd(D, K2) == 5 and (gcd(D, K3) == 1),
        "D > 0 and gcd(D, K2) == 5 and (gcd(D, K3) == 1)",
    )
    for r in (4, 5, 6, 7, 8, 9, 10):
        sw = Q * 3 + P * r
        D = 2 ** sum(sw) - 3 ** len(sw)
        require(D > 0 and gcd(D, K3) == 1, "D > 0 and gcd(D, K3) == 1")
    require(checks == 140, "checks == 140")
