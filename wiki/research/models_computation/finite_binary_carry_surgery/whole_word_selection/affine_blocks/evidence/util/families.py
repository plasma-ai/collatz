"""Full-modulus affine identities, every phase cap, and closed-language fixtures."""

import itertools
from fractions import Fraction as F

from .checks import require
from .constructors import model
from .ring import orbit
from .words import affine, numerator

U = "1101" * 3
V = {0: "101110111011", 2: "10111010110101", 3: "101110101001110"}
A = 3**9
C = numerator(U)


def check_maps_and_caps():
    srca = F(6561, 1024)
    srcb = F(10181, 1024)
    tara = F(4779, 1024)
    tarb = F(6455, 1024)
    for e, v in V.items():
        qa, qb, us = affine(U + "0" * e)
        va, vb, vs = affine(v)
        require(qa == va == F(A, 2 ** (12 + e)), "qa == va == F(A, 2 ** (12 + e))")
        require(
            numerator(v) == 36101 + 39 * 2 ** (7 + e),
            "numerator(v) == 36101 + 39 * 2 ** (7 + e)",
        )
        require(
            qb * F(59, 32) + F(39, 32) == va * F(39, 32) + vb,
            "qb * F(59, 32) + F(39, 32) == va * F(39, 32) + vb",
        )
        for a, b in us:
            require(srca >= a and srcb >= b, "srca >= a and srcb >= b")
        if e == 0:
            aa, bb = vs[-1]
            for a, b in vs:
                require(aa >= a and bb >= b, "aa >= a and bb >= b")
        else:
            a5, b5 = vs[5]
            require(a5 * F(59, 32) == tara, "a5 * F(59, 32) == tara")
            require(a5 * F(39, 32) + b5 == tarb, "a5 * F(39, 32) + b5 == tarb")
            for a, b in vs:
                require(tara >= a * F(59, 32), "tara >= a * F(59, 32)")
                require(
                    (tara - a * F(59, 32)) * F(C, 32768 - A) + tarb - a * F(39, 32) - b
                    >= 0,
                    "(tara - a * F(59, 32)) * F(C, 32768 - A) + tarb - a * F(39, 32) - b >= 0",
                )
    require(srca > tara and srcb > tarb, "srca > tara and srcb > tarb")
    require(
        tara > F(59, 32) and tarb > F(39, 32), "tara > F(59, 32) and tarb > F(39, 32)"
    )
    require((59 * 27 + 39) % 32 == 0, "(59 * 27 + 39) % 32 == 0")
    require((59 * 27 + 39) // 32 % 2 == 1, "(59 * 27 + 39) // 32 % 2 == 1")
    require((A * 1115 + C) % 4096 == 0, "(A * 1115 + C) % 4096 == 0")


def check_fixture(es):
    row = model(es)
    require(row is not None and row["descent"], "row is not None and row['descent']")
    w = row["source"]
    v = row["target"]
    D, nums = orbit(w)
    s = row["s"]
    xs = [F(s * x, D) for x in nums]
    inds = []
    pos = 0
    for e in es:
        inds.append(pos)
        pos += 12 + e
    N = max((xs[i] for i in inds))
    require(
        min((xs[i] for i in inds)) >= F(C * s, 32768 - A),
        "min((xs[i] for i in inds)) >= F(C * s, 32768 - A)",
    )
    require(
        F(row["source_max"]) == (6561 * N + 10181 * s) / 1024,
        "F(row['source_max']) == (6561 * N + 10181 * s) / 1024",
    )
    require(
        F(row["target_max"]) == (4779 * N + 6455 * s) / 1024,
        "F(row['target_max']) == (4779 * N + 6455 * s) / 1024",
    )
    require(
        F(row["source_max"]) - F(row["target_max"]) == (891 * N + 1863 * s) / 512,
        "F(row['source_max']) - F(row['target_max']) == (891 * N + 1863 * s) / 512",
    )
    D2, ns2 = orbit(v + v)
    Q = 2 ** len(v)
    B = 3 ** v.count("1")
    _, ns = orbit(v)
    require(
        D2 == (Q + B) * D and ns2[0] == (Q + B) * ns[0],
        "D2 == (Q + B) * D and ns2[0] == (Q + B) * ns[0]",
    )
    row["p"] = len(w)
    row["k"] = w.count("1")
    row["D_has_23"] = D % 23 == 0
    row["D_has_13"] = D % 13 == 0
    row["source_anchor_mod23"] = int(xs[0]) % 23
    row["source_anchor_mod13"] = int(xs[0]) % 13
    return row


def decode_trace(e):
    S = 36101 + 39 * 2 ** (7 + e)
    rem = S
    k = 9
    bits = ""
    for j in range(12 + e):
        if rem % 2:
            if k == 0:
                return {
                    "tail": e,
                    "step": j,
                    "error": "tenth odd bit",
                    "prefix": bits,
                    "remaining": rem,
                }
            rem = (rem - 3 ** (k - 1)) // 2
            k -= 1
            bits += "1"
        else:
            rem //= 2
            bits += "0"
        if rem < 0:
            return {
                "tail": e,
                "step": j + 1,
                "error": "negative remaining numerator",
                "prefix": bits,
                "remaining": rem,
                "odds_left": k,
            }
    return {"tail": e, "prefix": bits, "remaining": rem, "odds_left": k}


def check():
    check_maps_and_caps()
    fixtures = [
        check_fixture(es)
        for es in ([3], [2, 3], [0, 3, 3, 3, 3], [2, 3, 3, 3, 3], [2] * 9 + [3] * 14)
    ]
    require(
        fixtures[3]["D_has_23"] and fixtures[3]["source_anchor_mod23"] != 0,
        "fixtures[3]['D_has_23'] and fixtures[3]['source_anchor_mod23'] != 0",
    )
    require(
        fixtures[4]["D_has_23"] and fixtures[4]["D_has_13"],
        "fixtures[4]['D_has_23'] and fixtures[4]['D_has_13']",
    )
    require(
        fixtures[4]["source_anchor_mod23"] != 0
        and fixtures[4]["source_anchor_mod13"] != 0,
        "fixtures[4]['source_anchor_mod23'] != 0 and fixtures[4]['source_anchor_mod13'] != 0",
    )
    pass
    checked = 0
    for n in range(1, 7):
        for es in itertools.product((0, 2, 3), repeat=n):
            if 2 ** sum((12 + e for e in es)) <= A**n:
                continue
            check_fixture(es)
            checked += 1
    require(checked == 146, "complete positive closed tail domain through six blocks")
    return {"fixtures": fixtures, "closed_tail_words": checked}
