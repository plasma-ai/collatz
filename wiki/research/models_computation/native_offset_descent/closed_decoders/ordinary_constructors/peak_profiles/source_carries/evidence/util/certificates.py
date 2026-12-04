"""Literal rows, finite forbidden prefixes, and symbolic terminal fibres."""

from fractions import Fraction as F
from itertools import product

from .checks import require
from .exact import P, Q, ZF, affine, compose, data, escape, follow, read, v2, value

FIXED = (2, 2, 2, 2, 1, 2, 5, 4, 6, 2, 2, 1, 2, 1, 4)
WORD = FIXED + (1, 1)
KAPPA = 78151589168
PERIOD = 125524238436


def source_roots():
    bank = read("root_escape.json")
    require(len(bank) == 18, "eighteen selected boundaries")
    keys = set()
    for item in bank:
        m, s, b = item["state"]
        l = item["next"]
        keys.add((m, s, b, l))
        n, E = 5 * m + 7, 8 * m + 11
        nn, ee = 5 * l + 7, 8 * l + 11
        precision = E + ee
        C = 3**nn * 2 ** (8 * m) + 2**E * 2 ** (8 * l)
        r = -C * pow(3 ** (n + nn), -1, 2**precision) % 2**precision
        a, c = F(2) ** s, F(b)
        for e in item["prefix"]:
            a, c = 3 * a, 3 * c + 1
            require(v2(a * r + c) == e < v2(a) + precision, "root prefix native")
            a, c = a / 2**e, c / 2**e
        a, c = 3 * a, 3 * c + 1
        require(len(item["prefix"]) + 1 == item["step"], "root boundary position")
        require((str(a), str(c), str(-c / a)) == (item["a"], item["c"], item["zero"]), "root reconstruction")
        require(v2(a * r + c) >= v2(a) + precision, "unresolved source cylinder")
        for full, name in ((False, "escape"), (True, "full_pq_escape")):
            j, total, word = escape(-c / a, full_pq=full)
            expected = item[name]
            require((j, total, word) == (expected["step"], expected["source_even_count"], expected["source_word"]), "literal forbidden prefix")
            if not full:
                require(v2(a) + total - 7 == item["target_valuation_upper_bound"], "valuation cap")
    require(len(keys) == 18, "distinct boundary inputs")


def main_row():
    C = 3**12 * 2**16 + 2**27 * 2**8
    precision = 54
    r = -C * pow(3**29, -1, 2**precision) % 2**precision
    require(r == 7143206753206272, "recurring AB then P guard")
    require(r % 2**46 == 35963591262208, "coarser guard")
    require((r - r % 2**46) // 2**46 == 101, "quotient modulo 256")
    a, c = F(1, 128), F(1)
    products = []
    require(v2(a * r + c) == 0, "odd initial target")
    for e in WORD:
        a, c = 3 * a, 3 * c + 1
        products.append((a, c))
        require(v2(a * r + c) == e < v2(a) + precision, "guarded native exponent")
        a, c = a / 2**e, c / 2**e
    src = F(3**17, 2**27), F(1, 2048)
    dest = F(1, 2**20), F(9489, 4096)
    require((a, c) == compose(dest, src), "guarded row identity")
    require((len(WORD), sum(WORD), -7 + 27 - sum(WORD)) == (17, 40, -20), "both counts and debt")
    for prod in products:
        gap = products[0][0] - prod[0], products[0][1] - prod[1]
        require(gap[0] >= 0 and value(gap, ZF) >= 0, "complete row maximum")
    require(products[0] == (F(3, 128), F(4)), "literal maximum")
    gap = F(497664, 13) - F(3, 128), F(1684, 13) - 4
    require(gap[0] > 0 and value(gap, ZF) > 0, "unchanged global source charge")
    z_from_x = F(13, 93312), F(-319, 93312)
    hin = compose((F(1, 128), F(1)), z_from_x)
    hout = compose(dest, z_from_x)
    for q, c0 in ((3, 1), (3, -1), (5, 1)):
        lhs = compose(affine(WORD, q, c0), hin)
        rhs = compose(hout, affine(P + P + Q, q, c0))
        require((lhs == rhs) == ((q, c0) == (3, 1)), "altered-map row control")

    # A legitimate ordinary finite fixture of the weaker cylinder is excluded
    # by the recurring source guard and has a different last exponent.
    k = 23119
    z = F(35963591262208 + 2**46 * k)
    x = (93312 * z + 319) / 13
    require(x == 11677573021647546754939 and k % 256 == 79, "weak-guard fixture")
    qn, qe, qN = data(Q)
    incoming = (2**qe * x - qN) / 3**qn
    xx, ip = follow(incoming, Q, ordinary=True)
    require(xx == x, "weak fixture incoming Q")
    _, sp = follow(x, P + P + Q + P + Q, ordinary=True)
    end, tp = follow(z / 128 + 1, FIXED + (1, 2), ordinary=True)
    require(end == value((F(1, 2**21), F(9489, 8192)), value(src, z)), "weak fixture distinct endpoint")
    require(max(tp) == 38130256880500228 < max(ip + sp) == 62280389448786916026340, "weak fixture complete maxima")


def mul(a, u):
    return a * u[0], a * u[1]


def add(u, b):
    return u[0], u[1] + b


def sub(u, v):
    return u[0] - v[0], u[1] - v[1]


def symbolic_native(u, word):
    products = []
    for e in word:
        prod = add(mul(3, u), 1)
        require(prod[1] != 0 and v2(prod[1]) == e, "symbolic constant valuation")
        require(v2(prod[0]) + KAPPA > e, "symbolic varying term valuation")
        products.append(prod)
        u = mul(F(1, 2**e), prod)
    return u, products


def terminal_family():
    A, C, r = 3**16, 22000034, 35963591262208
    modulus = 13 * 3**23
    residue = pow(2, KAPPA, modulus)
    require((5 * residue - C) % A == 0, "integral quotient k")
    require((5 * residue - C - A * 1249) % 3**23 == 0, "incoming Q residue")
    require((5 * residue - C - A * 5) % 13 == 0, "ordinary normalization residue")
    require(pow(2, PERIOD, modulus) == 1, "infinite exponent progression")
    z = F(5 * 2**46, A), F(r) - F(2**46 * C, A)
    x = add(mul(F(93312, 13), z), F(319, 13))
    incoming_z = mul(F(1, 2187), add(mul(2048, z), -1))
    incoming_x = add(mul(F(93312, 13), incoming_z), F(319, 13))
    y = add(mul(F(1, 128), z), 1)
    for u in (z, x, incoming_z, incoming_x, y):
        require(value(u, residue).denominator == 1, "symbolic ordinary integrality")
        require((u[0] * modulus).denominator == 1, "whole progression integrality")
        require(u[0] > 0 and value(u, 2**32) > 0, "whole progression positivity")
    end, ip = symbolic_native(incoming_x, Q)
    require(end == x, "actual incoming Q")
    _, sp = symbolic_native(x, P + P + Q + P + Q)
    u, tp = symbolic_native(y, FIXED)
    prod = add(mul(3, u), 1)
    require(prod == (F(10), F(0)), "variable production 10 times 2^kappa")
    require(F(10, 2) == 5 and F(3 * 5 + 1, 16) == 1, "terminal labels five and one")
    tp.extend((prod, (F(0), F(16))))
    M = add(mul(F(16, 3), x), F(-4, 3))
    require(M in ip, "actual source maximum attained")
    for prod in ip + sp:
        gap = sub(M, prod)
        require(gap[0] >= 0 and value(gap, 2**32) >= 0, "all source productions")
    for prod in tp:
        gap = sub(M, prod)
        require(gap[0] > 0 and value(gap, 2**32) > 0, "all target productions strictly lower")
        gap = sub(tp[0], prod)
        require(gap[0] >= 0 and value(gap, 2**32) >= 0, "terminal prefix maximum")
    require(sum(FIXED) + 1 + 4 == 43, "terminal even count kappa plus 43")
    za = add(mul(F(3**17, 2**27), z), F(1, 2048))
    require(za[0] / 2**23 == F(15, 16), "terminal state coefficient")
    require(za[1] / 2**23 + F(7441, 2**15) == 0, "terminal state constant")
    for full, expected in ((False, (34, 53)), (True, (35, 54))):
        j, total, _ = escape(z[1], full_pq=full)
        require((j, total) == expected, "terminal family source escape")
        require(v2(z[0]) + KAPPA > total - 7, "family shares forbidden prefix")


def residue_fixtures():
    bank = read("residue_fixtures.json")
    seen = set()
    for row in bank["fixtures"]:
        r = row["lift"]
        window = tuple(row["source_window"])
        seen.add((r, window))
        x, z, y = (F(row[key]) for key in ("x", "z", "target"))
        require(z == (13 * x - 319) / 93312 and z.denominator == 1, "ordinary fixture coordinate")
        require(z % 13 == 10 and x % 5 == r % 5, "actual source residues")
        require(y == (x - r) / 5 and y.denominator == 1 and y > 0, "five-residue entry")
        n, E, N = data(Q)
        incoming = (2**E * x - N) / 3**n
        xx, ip = follow(incoming, Q, ordinary=True)
        require(xx == x, "fixture incoming Q")
        sw = sum((P * m + Q for m in window), ()) + P
        _, sp = follow(x, sw, ordinary=True)
        target_word = tuple(row["target_word"])
        yy, tp = follow(y, target_word, ordinary=True)
        xp, _ = follow(x, P * window[0] + Q, ordinary=True)
        expected = (F(2) ** row["output_scale"] * xp + F(row["output_offset_numerator"])) / 5
        require(yy == expected, "residue entry state identity")
        require(tuple(row["source_type"]) == data(P * window[0] + Q)[:2], "fixture source type")
        require(tuple(row["target_type"]) == (len(target_word), sum(target_word)), "fixture target type")
        require(max(tp) == F(row["target_peak"]) < max(ip + sp) == F(row["actual_source_prefix_peak"]), "fixture full-height decrease")
    require(seen == {(r, w) for r in (10, 2, 4, 6, 8) for w in product((1, 2), repeat=3)}, "all forty entry fixtures")
    row = bank["grouped_calibration"]
    x, y = F(row["source"]), F(row["target"])
    source = P * 4 + Q * 2
    n, E, N = data(source)
    D = 2**E - 3**n
    require(x == F(N, D) and x.denominator != 1 and D % 5 == 0, "resonant rational only")
    require(x.denominator % 5 != 0 and x.numerator * pow(x.denominator, -1, 5) % 5 == 4, "five-integral rational residue")
    require(y == (x - 4) / 5, "resonant entry")
    xx, sp = follow(x, source)
    yy, tp = follow(y, tuple(row["target_word"]))
    require(xx == x and yy != y and yy == F(row["target_endpoint"]), "rational target fails return")
    require((n, E, len(tp), sum(row["target_word"])) == (34, 54, 34, 74), "rational count debt")
    require(max(tp) < max(sp), "rational height does not repair count debt")


def run():
    source_roots()
    main_row()
    terminal_family()
    residue_fixtures()
