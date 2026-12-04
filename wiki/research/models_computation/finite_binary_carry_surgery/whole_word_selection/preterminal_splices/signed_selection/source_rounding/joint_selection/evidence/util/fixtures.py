"""Literal witnesses, complete finite joins and source-only construction checks."""

from collections import defaultdict
from fractions import Fraction
from math import gcd

from . import arcs, distance, returns, rounding
from .core import affine, canon, check, integral, numerical_set, phase, words

CONTROLS = [
    (5, 19, 3),
    (13, 283, 3),
    (233, 1489, 3),
    (1, 1, 3),
    (-1, 5, 3),
    (-1, 17, 3),
    (1, 13, 5),
    (1, 17, 5),
]
CYCLES = [
    (1907, 6418),
    (1663, 7228),
    (1535, 7876),
    (1651, 8650),
    (1079, 9730),
    (1223, 9784),
    (1555, 10540),
    (1439, 11512),
    (1159, 12052),
    (983, 13618),
    (1655, 14104),
    (1111, 15076),
    (647, 15490),
    (1015, 16624),
    (1367, 17992),
    (919, 19450),
    (1175, 23824),
    (727, 28036),
]


def identities():
    # Small complete algebra panels, plus the literal nontrivial witnesses.
    for p, k in [(3, 1), (4, 2), (5, 3), (6, 3)]:
        A, Q = 3**k, 2**p
        D, H = Q - A, Q + A
        check(gcd(D, H) == 1, "coprime paired factors")
        data = [(w, affine(w)[1]) for w in words(p, k)]
        for u, su in data:
            for v, sv in data:
                check(affine(u + v)[1] == A * su + Q * sv, "complete paired numerator")
                for d in [1, 5, 13, 233]:
                    left = d * (A * su + Q * sv) % (D * H) == 0
                    right = d * (su + sv) % D == 0 and d * (su - sv) % H == 0
                    check(left == right, "full paired divisibility equivalence")
                    check(
                        left == integral(u + v, offset=d),
                        "paired payment and all positive native phases",
                    )
    for b, c, r in [
        ("1101111", "001010", "1100010010010111"),
        ("0101111", "011110111011", "111000"),
    ]:
        ab, sb, qb = affine(b)
        ac, sc, qc = affine(c)
        ar, sr, qr = affine(r)
        sw = affine(b + r)[1]
        sv = affine(c + r)[1]
        check(qb * sv - qc * sw == ar * (qb * sc - qc * sb), "shared arc identity")
    check(
        phase("0000") == [0, 0, 0, 0] and not integral("0000"),
        "all-zero positivity boundary",
    )
    # Every small doubled word admits a balanced half-window, including powers.
    for p, k in [(3, 2), (4, 2), (5, 3)]:
        for w in words(2 * p, 2 * k):
            ww = w + w
            check(
                any(ww[j : j + p].count("1") == k for j in range(2 * p)),
                "balanced half-window completeness",
            )


def two_site():
    layout = ("0101111", "1", "1100", "0", "011110111011", "011010110010")
    result = arcs.solve_layout(layout, 233, 7, 23824)
    check(
        (result["D"], result["N"], result["H"]) == (24062143, 103271, 14753),
        "full target factors",
    )
    check(
        result["local_sizes"] == [30, 134] and result["total_pairs"] == 4020,
        "local domain sizes",
    )
    check(result["base_intercepts"] == [19171, 937], "normalized local origins")
    check(
        result["coefficients"] == [2187, 8192] and result["S0_over_G"] == 7512695,
        "coupled cofactor row",
    )
    check(
        result["full_paid_pairs"] == 2
        and result["cofactor_residues"] == 2850
        and result["first_missing_residue"] == 1,
        "finite joint residue coverage",
    )
    check(len(result["accepted"]) == 1, "unique strictly capped local output")
    rec = result["accepted"][0]
    check(
        (rec["minimum"], rec["maximum"], rec["least_period"]) == (647, 15490, 26),
        "native primitive target",
    )
    check(rec["local_coordinates"] == [4069, 327], "selected local coordinates")
    check(
        7512695 + 2187 * 4069 + 8192 * 327 == 14753 * 1294,
        "explicit new-factor certificate",
    )
    seed = result["ordinary_seed_certificate"]
    check(
        (seed["exponent"], seed["endpoint_exponent"], seed["h"], seed["J"])
        == (17618471, 17618446, 11265, 271060040895),
        "proper arc and canonical seed",
    )
    check(
        seed["signed_height_interval"] == ["634843817/59049", "11912"],
        "complete signed height interval",
    )
    peak = seed["whole_prefix_cost"]
    check(
        (
            peak["prefix_length"],
            peak["numerator_power_coefficient"],
            peak["numerator_constant"],
            peak["denominator"],
        )
        == (15, 531441, -1225371726839808, 1410554953728),
        "all-prefix ordinary seed cost",
    )
    full = arcs.joint_rectangle(layout, 233, 23824)
    check(
        full["domain_sizes"] == [220, 924]
        and full["full_native_pairs"] == 3
        and full["full_unit_pairs"] == 0,
        "full joint rectangle without separate local filters",
    )
    check(
        sorted((int(z["minimum"]), int(z["maximum"])) for z in full["paid"])
        == [(647, 15490), (727, 28036), (1015, 16624)],
        "all complete paid outputs",
    )
    check(
        any(
            z["strict_height"] and not z["separate_local_matches"] for z in full["paid"]
        ),
        "joint payment can escape individual matching",
    )
    unit = arcs.seed_exponent("11011010", 1)
    check(unit["exponent"] == 158, "unit canonical prefix control")
    y = (2 ** unit["exponent"] - unit["dS"]) // unit["A"]
    check(y.bit_length() == 151, "complete unit seed bit cost")
    z = y
    for bit in unit["U"]:
        check(z % 2 == int(bit), "unit seed native parity")
        z = (3 * z + 1) // 2 if bit == "1" else z // 2
    check(z == 2**150, "unit seed power endpoint")


def source_construction():
    sizes = [6, 20, 676, 0, 2, 174, 14, 8]
    accepted = [1, 1, 15, 0, 0, 0, 1, 0]
    for (d, x, m), size, cap in zip(CONTROLS, sizes, accepted):
        w = rounding.cycle_word(x, d, m)
        rec = rounding.run(w, d, m, "crosscentre")
        check(
            rec["counts"]["distinct_half_words_all_centres"] == size,
            "exact source-derived half library",
        )
        check(len(rec["hits"]) == cap, "complete native cap controls")
        for mode in ["complement", "rounding", "crosscell"]:
            other = rounding.run(w, d, m, mode)
            if mode == "complement":
                check(
                    other["counts"].get("integral_target_necklaces", 0) == 0,
                    "bounded complementary-source first test",
                )
            else:
                check(
                    all(
                        z["least_period"] <= len(w)
                        for z in other["hits"] + other["integral_not_capped"]
                    ),
                    "bounded common-centre outcomes are squares",
                )
        if (d, x, m) != (233, 1489, 3):
            continue
        check(
            rec["counts"]["rotation_pairs"] == 56 and rec["counts"]["cells"] == 366,
            "complete parameter partition",
        )
        check(
            rec["counts"]["paid_pairs_before_dedup"] == 102
            and rec["counts"]["integral_target_necklaces"] == 17,
            "full source-dependent paired join",
        )
        primitive = [z for z in rec["hits"] if z["least_period"] == 26]
        check(
            len(primitive) == 1
            and primitive[0]["minimum"] == "647"
            and primitive[0]["maximum"] == "15490",
            "source-derived primitive target",
        )
        u, v = "1110110101100", "1000111101110"
        check(
            canon(u + v) == canon(primitive[0]["u"] + primitive[0]["v"]),
            "literal target reconstruction",
        )
        check((affine(u)[1], affine(v)[1]) == (10489, 39995), "literal half numerators")
        check(
            (10489 - 39995) // 14753 == -2 and (10489 + 39995) % 1631 == 1554,
            "new factor paid without unit transfer",
        )
        expected = [
            3839,
            5875,
            8929,
            13510,
            6755,
            10249,
            15490,
            7745,
            11734,
            5867,
            8917,
            13492,
            6746,
            3373,
            5176,
            2588,
            1294,
            647,
            1087,
            1747,
            2737,
            4222,
            2111,
            3283,
            5041,
            7678,
        ]
        check(phase(u + v, offset=233) == expected, "every literal target phase")
        for target, centre, theta in [
            (u, "1111100001011", Fraction(7, 24)),
            (v, "1000010111111", Fraction(7, 12)),
        ]:
            B = "1011111110000"
            check(
                centre in rounding.odd_rotations(w),
                "centre from the same ordinary source",
            )
            family = rounding.rounded_words(
                rounding.positions(B), rounding.positions(centre), theta, 13, 3
            )
            check(
                (affine(target)[1], target) in family,
                "source-only position construction",
            )
        cut = expected.index(647)
        rotated = (u + v)[cut:] + (u + v)[:cut]
        check(rotated == "11110111011101101011001000", "same priced proper-arc target")


def complete_control():
    d = 233
    w = rounding.cycle_word(1907, d)
    p = len(w)
    k = w.count("1")
    a, s, q = affine(w)
    D, H = q - a, q + a
    xs = phase(w, offset=d)
    M = max(xs)
    check(w == "1101101101010" and M == 6418 and M < q, "small native source")
    check(
        gcd(1907, d) == 1 and d == D // gcd(D, s),
        "proper conductor without common scaling",
    )
    ns = numerical_set(p, k)
    groups = defaultdict(list)
    for su, u in ns.items():
        groups[su % (H // gcd(H, d))].append((su, u))
    hits = {}
    paid = 0
    for group in groups.values():
        for i, (su, u) in enumerate(group):
            for sv, v in group[i:]:
                if (su + sv) % (D // gcd(D, d)):
                    continue
                paid += 1
                W = u + v
                yy = phase(W, offset=d)
                check(integral(W, offset=d), "complete native divisor and every parity")
                least = next(
                    j
                    for j in range(1, 2 * p + 1)
                    if 2 * p % j == 0 and W == W[:j] * (2 * p // j)
                )
                hits.setdefault(canon(W), (int(min(yy)), int(max(yy)), least))
    check(
        len(ns) == 1287 and paid == 204 and len(hits) == 18,
        "complete doubled-signature enumeration",
    )
    check(
        sorted((lo, hi) for lo, hi, _ in hits.values()) == sorted(CYCLES),
        "all complete maxima and minima",
    )
    check(
        sum(t == 13 for _, _, t in hits.values()) == 15
        and sum(t == 26 for _, _, t in hits.values()) == 3,
        "powers remain included",
    )
    check(
        not any(hi < M for _, hi, _ in hits.values()),
        "no smaller doubled-signature output",
    )
    check(
        not rounding.run(w, d, 3, "crosscentre")["hits"],
        "source-derived subfamily inherits obstruction",
    )


def false_inputs():
    w = "00011111011011011001"
    u = "10000111001111111100"
    v = "11011011110111000100"
    a, sw, q = affine(w)
    d = q - a
    H = q + a
    check(
        (sw, affine(u)[1], affine(v)[1], d, H)
        == (5882504, 10622555, 1142453, 517135, 1580017),
        "centred numerator data",
    )
    check(
        affine(u)[1] == sw + 3 * H and affine(v)[1] == sw - 3 * H,
        "centred full-modulus payment",
    )
    check(
        integral(w, offset=d) and integral(u + v, offset=d),
        "native centred source and target",
    )
    check(
        (max(phase(w, offset=d)), max(phase(u + v, offset=d))) == (14997164, 91017752),
        "centred payment does not imply cap",
    )
    check(min(phase(u + v, offset=d)) == 422201, "centred target minimum")
    r8 = {x: (y, s, w) for x, y, s, w in returns.rows(8, 5)}
    check((r8[248][0], r8[249][0]) == (242, 238), "ordinary unit return order reversal")
    check(
        (r8[248][2], r8[249][2]) == ("00011111", "10110110"),
        "order reversal exact parity words",
    )
    r5 = {x: (y, s, w) for x, y, s, w in returns.rows(5, 3)}
    check((r5[25][0], r5[28][0]) == (22, 26), "ordinary unit return expansion")
    check((r5[25][2], r5[28][2]) == ("10110", "00111"), "expansion exact parity words")


def collision_scope():
    for p, k in [(10, 6), (13, 8), (16, 10), (18, 11), (20, 12)]:
        rec = distance.run(p, k)
        if (p, k) == (10, 6):
            check(rec["collisions"] == 0, "small new-factor collision control")
        else:
            check(
                rec["first"][0]["distance"] == 3 and rec["distance_one"] == 0,
                "bounded rank-distance obstruction to one-cell pairing",
            )
