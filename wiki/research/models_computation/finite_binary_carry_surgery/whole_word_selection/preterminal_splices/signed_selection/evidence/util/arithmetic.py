"""Exact decoder fixtures, complete control signatures, rotation blocks and all-r bases."""

from .common import require
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from .common import cycle, word, data, phases, splice, canonical_seed


def necklace(w):
    return min((w[i:] + w[:i] for i in range(len(w))))


def replay():
    for d, start, cut, u, y, expected in (
        (5, 1327, 25, "100", 9, (5, 710, 142, 49, 76)),
        (13, 431, 3, "101", 445, (13, -26, -2, 485, 842)),
    ):
        src = cycle(start, d)
        r = splice(d, src, cut, u, y=y)
        require(
            tuple((r[k] for k in ("Delta", "J", "h", "Z", "tmax"))) == expected,
            "tuple((r[k] for k in ('Delta', 'J', 'h', 'Z', 'tmax'))) == expected",
        )
        require(
            r["in_interval"] and min(r["target"]) > 0,
            "r['in_interval'] and min(r['target']) > 0",
        )
        require(
            word(r["target"]) == u + word(src)[cut:],
            "word(r['target']) == u + word(src)[cut:]",
        )
        require(r["t"] == 5, "r['t'] == 5")
        print("replay", r)


def even_arc_completeness():
    for a, d, srcmin, tgtmin in (
        (3, 5, 187, 19),
        (3, 13, 283, 319),
        (5, 1, 13, 17),
        (5, 1, 17, 1),
        (3, -1, 17, 5),
    ):
        src, tgt = (cycle(srcmin, d, a), cycle(tgtmin, d, a))
        require(
            min(src) == srcmin and min(tgt) == tgtmin,
            "min(src) == srcmin and min(tgt) == tgtmin",
        )
        require(max(tgt) < max(src), "max(tgt) < max(src)")
        ws, wt = (word(src), word(tgt))
        require(
            ws[-1] == wt[-1] == "0" and wt[0] == "1",
            "ws[-1] == wt[-1] == '0' and wt[0] == '1'",
        )
        r = splice(d, src, len(src) - 1, wt[:-1], a=a)
        require(r["target"] == tgt, "r['target'] == tgt")
        require(
            r["h"] == srcmin - tgtmin and r["in_interval"],
            "r['h'] == srcmin - tgtmin and r['in_interval']",
        )
        print(
            "R=0-completeness",
            a,
            d,
            srcmin,
            tgtmin,
            "Delta",
            r["Delta"],
            "J",
            r["J"],
            "h",
            r["h"],
            "interval",
            r["interval"],
        )


def local_collisions():
    for a, d, start in ((3, -1, 5), (3, -1, 17), (5, 1, 1), (5, 1, 13), (5, 1, 17)):
        src = cycle(start, d, a)
        w = word(src)
        p, k = (len(w), w.count("1"))
        A, S, Q = data(w, a)
        D = Q - A
        groups = {}
        for pos in combinations(range(p), k):
            v = "".join(("1" if j in pos else "0" for j in range(p)))
            Av, Sv, Qv = data(v, a)
            if d * Sv % D == 0:
                cv = phases(v, d, a)
                require(
                    all((x.denominator == 1 and x > 0 for x in cv)),
                    "all((x.denominator == 1 and x > 0 for x in cv))",
                )
                groups[necklace(v)] = (int(min(cv)), int(max(cv)))
        relations = []
        if abs(D) > 1:
            for x in range(-p + 1, p):
                for y in range(-k + 1, k):
                    if (x, y) == (0, 0):
                        continue
                    z = pow(2, x, abs(D)) * pow(a, -y, abs(D)) % abs(D)
                    if z in (1, abs(D) - 1):
                        relations.append((x, y, 1 if z == 1 else -1))
        print(
            "collision-control",
            a,
            d,
            start,
            "signature",
            (p, k),
            "D",
            D,
            "necklaces",
            sorted(groups.items()),
            "short_relations",
            relations,
        )
        if (a, d, start) == (3, -1, 17):
            require(len(groups) == 1, "len(groups) == 1")
            require(
                groups == {"00011110111": (17, 136)},
                "complete 330-word control signature",
            )
            require(
                relations == [(-2, 5, -1), (2, -5, -1)],
                "complete bounded control relations",
            )
        if a == 5 and start in (13, 17):
            require(
                sorted(groups.values()) == [(13, 208), (17, 108)],
                "sorted(groups.values()) == [(13, 208), (17, 108)]",
            )


def repetition_payment():
    for w in ("10", "11100", "11110111000"):
        A, S, Q = data(w)
        D = Q - A
        for j in (2, 3, 5):
            Aj, Sj, Qj = data(w * j)
            g = sum((Q**i * A ** (j - 1 - i) for i in range(j)))
            require(
                Qj - Aj == D * g and Sj == S * g, "Qj - Aj == D * g and Sj == S * g"
            )
            require(F(Sj, Qj - Aj) == F(S, D), "F(Sj, Qj - Aj) == F(S, D)")
            print("repeat-payment", w, j, "D", D, "g", g, "gcd(g,6D)", gcd(g, 6 * D))
    source, target = (cycle(95, 25), cycle(17, 25))
    require(
        word(source) == "11100" and word(target) == "10110100",
        "word(source) == '11100' and word(target) == '10110100'",
    )
    require(
        max(source) == 380 and max(target) == 74,
        "max(source) == 380 and max(target) == 74",
    )
    As, Ss, Qs = data(word(source))
    At, St, Qt = data(word(target))
    require(
        (Qs - As, Qt - At, St) == (5, 175, 119),
        "(Qs - As, Qt - At, St) == (5, 175, 119)",
    )
    require(
        gcd(7, 25 * (Qs - As)) == 1 and St % 7 == 0,
        "gcd(7, 25 * (Qs - As)) == 1 and St % 7 == 0",
    )
    r = splice(25, source, len(source) - 1, word(target)[:-1])
    require(
        r["target"] == target and r["h"] == 78 and r["in_interval"],
        "r['target'] == target and r['h'] == 78 and r['in_interval']",
    )
    print("new-cofactor-strict-native-descent", r)


def whole_rotation_blocks():
    w, d = ("11100", 5)
    rotations = [w[i:] + w[:i] for i in range(len(w))]
    source_max = max(phases(w, d))
    tested = equal = 0
    for j in (2, 3):
        for ids in product(range(len(w)), repeat=j):
            v = "".join((rotations[i] for i in ids))
            height = max(phases(v, d))
            require(height >= source_max, "height >= source_max")
            require(
                (height == source_max) == (len(set(ids)) == 1),
                "(height == source_max) == (len(set(ids)) == 1)",
            )
            tested += 1
            equal += height == source_max
    print(
        "whole-rotation-blocks",
        tested,
        "equal",
        equal,
        "strict-increases",
        tested - equal,
    )
    require((tested, equal) == (150, 10), "complete rotation-block counts")


def seed_signs():
    u = "11011010"
    t, y, c = canonical_seed(u)
    require(
        t == 158 and y.bit_length() == c.bit_length() == 151,
        "t == 158 and y.bit_length() == c.bit_length() == 151",
    )
    z = 123
    cur = z
    for b in u:
        require(cur % 2 == int(b), "cur % 2 == int(b)")
        cur = (3 * cur + 1) // 2 if int(b) else cur // 2
    require((z - y) % 2 ** len(u) == 0, "(z - y) % 2 ** len(u) == 0")
    print("canonical-unit-seed", t, y, c, "small-prefix", z, cur)
    src = cycle(283, 13)
    tgt = cycle(319, 13)
    u0 = word(tgt)[:-1]
    e, yy, cc = canonical_seed(u0, 13)
    r = splice(13, src, len(src) - 1, u0, y=yy)
    require(r["h"] == -36 and r["Z"] == 319, "r['h'] == -36 and r['Z'] == 319")
    print("complete-target-canonical-seed", e, yy, cc, "h", r["h"], "t", r["t"])


def all_r_controls():
    for a, d, w, H, expected in (
        (3, 1, "11100", "10", (47, 14)),
        (3, 1, "1100", "10", (37, 2)),
        (3, -1, "110", "1", (11, 4)),
        (3, -1, "11110111000", "1", (2465, 2224)),
        (5, 1, "1110000", "11000", (971, 36)),
        (5, 1, "1100100", "11000", (971, 48)),
    ):
        A, S, Q = data(w, a)
        ah, sh, qh = data(H, a)
        D = Q - A
        X = F(d * S, D)
        require(F(d * sh, qh - ah) == 1, "F(d * sh, qh - ah) == 1")
        numerator = D * (X - 1)
        require(numerator.denominator == 1, "numerator.denominator == 1")
        Dr = qh * Q - ah * A
        require(
            (abs(Dr), abs(numerator)) == expected and abs(Dr) > abs(numerator),
            "(abs(Dr), abs(numerator)) == expected and abs(Dr) > abs(numerator)",
        )
        require(gcd(Dr, ah) == 1, "gcd(Dr, ah) == 1")
        require(
            Q > A and qh > ah or (A > Q and ah > qh),
            "Q > A and qh > ah or (A > Q and ah > qh)",
        )
        print("all-r-exclusion", a, d, w, H, "first-D", Dr, "numerator", numerator)
    require(
        all((phases("10" * (r + 1)) == [F(1), F(2)] * (r + 1) for r in (1, 2, 3))),
        "all((phases('10' * (r + 1)) == [F(1), F(2)] * (r + 1) for r in (1, 2, 3)))",
    )
    src = [893, 1457, 2303, 3572, 1786]
    require(cycle(893, 235) == src, "cycle(893, 235) == src")
    A, S, Q = data(word(src))
    N = (Q - A) * (src[0] - 235)
    results = [
        (r, 4**r * Q - 3**r * A, N % (4**r * Q - 3**r * A)) for r in (1, 2, 3, 4)
    ]
    require(
        N == 3290
        and results == [(1, 47, 0), (2, 269, 62), (3, 1319, 652), (4, 6005, 3290)],
        "N == 3290 and results == [(1, 47, 0), (2, 269, 62), (3, 1319, 652), (4, 6005, 3290)]",
    )
    require(
        phases("1110010", 235) == [445, 785, 1295, 2060, 1030, 515, 890],
        "phases('1110010', 235) == [445, 785, 1295, 2060, 1030, 515, 890]",
    )
    require(results[-1][1] > N, "results[-1][1] > N")
    print("offset235-full-range", N, results)


def cyclotomic_scope():
    from sympy import cyclotomic_poly, Poly, symbols

    z = symbols("z")
    D, p, k, g = (1805, 11, 5, 452)
    require(
        D == 2**p - 3**k and pow(g, k, D) == 2 and (pow(g, p, D) == 3),
        "D == 2 ** p - 3 ** k and pow(g, k, D) == 2 and (pow(g, p, D) == 3)",
    )
    N = next((j for j in range(1, D + 1) if pow(g, j, D) == 1))
    phi = Poly(cyclotomic_poly(N, z), z)
    value = 0
    for coeff in phi.all_coeffs():
        value = (value * g + int(coeff)) % D
    require(value != 0, "value != 0")
    require(
        (N, value) == (684, 1521), "exact composite-modulus cyclotomic counterexample"
    )
    print("composite-order-not-cyclotomic-root", D, g, N, value)
    for a, d, x in ((3, -1, 17), (5, 1, 1), (5, 1, 13), (5, 1, 17)):
        w = word(cycle(x, d, a))
        p, k = (len(w), w.count("1"))
        A, S, Q = data(w, a)
        D = abs(Q - A)
        u = next((u for u in range(-p, p + 1) if (1 - u * k) % p == 0))
        v = (1 - u * k) // p
        g = pow(2, u, D) * pow(a, v, D) % D
        require(
            pow(g, k, D) == 2 % D and pow(g, p, D) == a % D,
            "pow(g, k, D) == 2 % D and pow(g, p, D) == a % D",
        )
        L = [
            k * t - p * j
            for j, t in enumerate((i for i, b in enumerate(w) if b == "1"))
        ]
        value = sum((pow(g, l, D) for l in L)) % D
        require(
            S % D == pow(a, k - 1, D) * value % D == 0,
            "S % D == pow(a, k - 1, D) * value % D == 0",
        )
        print("verified-source-height-identity", a, d, x, D, g, value)
    from math import comb

    require(comb(100, 50) > 2**96, "comb(100, 50) > 2 ** 96")
    print("unrestricted-window-entropy-counterexample", 100, 50, comb(100, 50), ">2^96")


def main():
    replay()
    even_arc_completeness()
    local_collisions()
    repetition_payment()
    whole_rotation_blocks()
    seed_signs()
    all_r_controls()
    cyclotomic_scope()
    print("All declared checks passed.")
