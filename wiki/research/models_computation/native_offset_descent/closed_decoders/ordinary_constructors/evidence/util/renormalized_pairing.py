"""Three contracting Farey blocks, all pairing powers, exact full heights.

The proof of L9706 supplies arbitrary ell. These checks reconstruct its
constants and exact rational full-height examples, not source coverage."""

from .checks import require


def run():
    from fractions import Fraction as F
    from math import gcd
    import random

    P = (1, 2, 1, 2, 2)
    Q = (1, 2, 1, 2, 1, 2, 2)
    U = P * 2 + Q
    V = P + Q
    c0 = F(319, 13)

    def af(w, base=3):
        a, b = (F(1), F(0))
        for e in w:
            a, b = (base * a / 2**e, (base * b + 1) / 2**e)
        return (a, b)

    def co(f, g):
        return (g[0] * f[0], g[0] * f[1] + g[1])

    def productions(w, h):
        a, b = h
        ans = []
        for e in w:
            a, b = (3 * a, 3 * b + 1)
            ans.append((a, b))
            a, b = (a / 2**e, b / 2**e)
        return ans

    def closed(w):
        a, b = af(w)
        if a >= 1:
            return None
        x = b / (1 - a)
        xs = []
        for e in w:
            xs.append(x)
            x = (3 * x + 1) / 2**e
        require(x == xs[0], "x == xs[0]")
        return xs

    def native_lower_bound(w):
        n, E = (len(w), sum(w))
        sl, of = af(w)
        N = int(of * 2**E)
        mod = 2 ** (E + 1)
        r = (2**E - N) * pow(3**n, -1, mod) % mod
        x = next((r + j * mod for j in range(3) if (r + j * mod) % 3 == 1))
        require(x > 0 and x % 2 == 1, "x > 0 and x % 2 == 1")
        cur = x
        for e in w:
            z = 3 * cur + 1
            require((z & -z).bit_length() - 1 == e, "(z & -z).bit_length() - 1 == e")
            cur = z >> e
        return (x, 3 * mod)

    b, bv = af(V)
    cq = bv / (1 - b)
    T = lambda x: (16 * x - 4) / 3
    require(
        b == F(531441, 524288) and cq == -F(1662005, 7153),
        "b == F(531441, 524288) and cq == -F(1662005, 7153)",
    )
    rng = random.Random(379)
    checks = 0
    for s in range(3):
        R = U + V * s
        a, ra = af(R)
        cp = ra / (1 - a)
        n, E = (len(R), sum(R))
        L, mod = native_lower_bound(R)
        require(
            (L, mod)
            == (
                (586557307, 805306368),
                (396654238115707, 422212465065984),
                (193880360612537968507, 221360928884514619392),
            )[s],
            "(L, mod) == ((586557307, 805306368), (396654238115707, 422212465065984), (193880360612537968507, 221360928884514619392))[s]",
        )
        require(
            cp
            == (
                F(595002959, 5077565),
                F(539279502558559, 1738366812781),
                F(403548442786221609839, 420491770248316829),
            )[s],
            "cp == (F(595002959, 5077565), F(539279502558559, 1738366812781), F(403548442786221609839, 420491770248316829))[s]",
        )
        require(
            (n, E) == (17 + 12 * s, 27 + 19 * s), "(n, E) == (17 + 12 * s, 27 + 19 * s)"
        )
        require(0 < a < 1 < b and a * a * b < 1, "0 < a < 1 < b and a * a * b < 1")
        require(R[-len(V) :] == V, "R[-len(V):] == V")
        require(
            cp > c0 and cq + (cp - cq) / b > c0, "cp > c0 and cq + (cp - cq) / b > c0"
        )
        for w in (R, V):
            aw, bw = af(w)
            bound = (F(16, 3) * aw, F(16, 3) * bw - F(4, 3))
            pr = productions(w, (F(1), F(0)))
            require(bound in pr, "bound in pr")
            require(
                all(
                    (
                        aa <= bound[0] and (bound[0] - aa) * c0 + bound[1] - bb >= 0
                        for aa, bb in pr
                    )
                ),
                "all((aa <= bound[0] and (bound[0] - aa) * c0 + bound[1] - bb >= 0 for aa, bb in pr))",
            )
        thresh1 = cq + b * (1 - a * a) * (cp - cq) / (1 - b * a * a)
        require(thresh1 < (195, 517, 2703)[s], "thresh1 < (195, 517, 2703)[s]")
        require(L > thresh1, "L > thresh1")
        Ks = []
        for ell in (1, 2, 4):
            A = a**ell
            K = 3 ** (n * ell) + 2 ** (E * ell)
            Ks.append(K)
            lam = (A * b + 1) / (b * (A + 1))
            rho = A * b * lam
            H = (lam, (1 - lam) * cq)
            W = R * ell
            tail = W[: -len(V)]
            S = W + V + tail
            require(W == tail + V, "W == tail + V")
            require(
                len(S) == 2 * len(W) and sum(S) == 2 * sum(W),
                "len(S) == 2 * len(W) and sum(S) == 2 * sum(W)",
            )
            require(
                co(H, af(S)) == co(af(W * 2), H), "co(H, af(S)) == co(af(W * 2), H)"
            )
            require(co(H, af(V)) == co(af(V), H), "co(H, af(V)) == co(af(V), H)")
            require(1 / b < lam < 1 and 0 < rho < 1, "1 / b < lam < 1 and 0 < rho < 1")
            threshold = cq + b * (1 - A * A) * (cp - cq) / (1 - b * A * A)
            require(cp < threshold <= thresh1 < L, "cp < threshold <= thresh1 < L")
            require(H[0] * L + H[1] > cp, "H[0] * L + H[1] > cp")
            require(
                all((3**12 * K % v.denominator == 0 for v in H)),
                "all((3 ** 12 * K % v.denominator == 0 for v in H))",
            )
            require(
                co(H, af(V, 5)) != co(af(V, 5), H), "co(H, af(V, 5)) != co(af(V, 5), H)"
            )
            found = 0
            for _ in range(3000):
                bs = [rng.choice((0, 1, 1, 1, 1, 1)) for _ in range(rng.randint(4, 30))]
                if not 0 in bs or not 1 in bs:
                    continue
                words = [W * 2 if k == 0 else V for k in bs]
                sw = sum(words, ())
                xs = closed(sw)
                if xs is None:
                    continue
                cuts = []
                idx = 0
                for part in words:
                    cuts.append(xs[idx])
                    idx += len(part)
                X = max(cuts)
                if X <= threshold or H[0] * X + H[1] <= cp:
                    continue
                tw = sum((S if k == 0 else V for k in bs), ())
                ys = closed(tw)
                require(
                    ys is not None and ys[0] == H[0] * xs[0] + H[1],
                    "ys is not None and ys[0] == H[0] * xs[0] + H[1]",
                )
                ms = max((3 * x + 1 for x in xs))
                mt = max((3 * y + 1 for y in ys))
                require(ms == T(X), "ms == T(X)")
                require(
                    mt
                    == max(
                        lam * ms + (1 - lam) * T(cq),
                        rho * ms + (1 - rho) * T(threshold),
                    )
                    < ms,
                    "mt == max(lam * ms + (1 - lam) * T(cq), rho * ms + (1 - rho) * T(threshold)) < ms",
                )
                checks += 1
                found += 1
                if found == 12:
                    break
            require(found == 12, "found == 12")
        require(
            all((gcd(x, y) == 1 for i, x in enumerate(Ks) for y in Ks[:i])),
            "all((gcd(x, y) == 1 for i, x in enumerate(Ks) for y in Ks[:i]))",
        )
    require(af(U + V * 3)[0] > 1, "af(U + V * 3)[0] > 1")
    KU1 = 3**17 + 2**27
    KU2 = 3**34 + 2**54
    require(KU1 == 3607 * 73013, "KU1 == 3607 * 73013")
    require(af(U)[0] * b * b < 1, "af(U)[0] * b * b < 1")
    for u, v in ((304, 601), (36508, 73012)):
        require(u % 4 == 0 and v <= 2 * u, "u % 4 == 0 and v <= 2 * u")
        n, E = (17 * u + 12 * v, 27 * u + 19 * v)
        gs = [gcd(pow(2, E, K) - pow(3, n, K), K) for K in (KU1, KU2)]
        require(
            gs == ([3607, 1] if u == 304 else [73013, 1]),
            "gs == ([3607, 1] if u == 304 else [73013, 1])",
        )
    require(checks == 108, "checks == 108")
