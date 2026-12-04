"""Declared native witnesses and the exact finite scopes of the signed repair."""

from math import gcd

from .common import canonical_seed, cycle, data, require, splice, step, word
from . import basin, costs, symbolic


def terminating_trace(y, d):
    trace, seen = [], set()
    while y != 1:
        require(y not in seen, "terminating witness must not repeat")
        require(
            0 < y < 10**12 and len(trace) < 10000,
            "termination certificate bound exhausted",
        )
        trace.append(y)
        seen.add(y)
        y = step(y, d)
    return trace + [1]


def arbitrary_endpoints():
    trace = terminating_trace(123, 1)
    require(
        trace
        == [
            123,
            185,
            278,
            139,
            209,
            314,
            157,
            236,
            118,
            59,
            89,
            134,
            67,
            101,
            152,
            76,
            38,
            19,
            29,
            44,
            22,
            11,
            17,
            26,
            13,
            20,
            10,
            5,
            8,
            4,
            2,
            1,
        ],
        "entire unit termination witness",
    )
    require(
        word(trace[:8]) == "11011010" and max(trace) == 314,
        "small arbitrary-endpoint representative",
    )
    e, y, c = canonical_seed("11011010")
    require(
        (e, y.bit_length(), c.bit_length()) == (158, 151, 151),
        "power-endpoint cost for the same word",
    )
    for d, n, m, U, R, y, endpoint, expected, power in (
        (13, 373, 653, "1101", "1010", 271, 476, (13, 78, 39, 6, 3, 319, 842), 19407),
        (
            233,
            11734,
            5875,
            "101010",
            "1101101",
            3689,
            1691,
            (1631, 50561, 13048, 31, 8, 4201, 6418),
            77353,
        ),
    ):
        src = cycle(n, d)
        cut = src.index(m)
        require(word(src)[cut:] == R, "actual retained source arc")
        rec = splice(d, src, cut, U, y=y)
        require(
            tuple(rec[key] for key in ("Delta", "J", "E", "h", "t", "Z", "tmax"))
            == expected,
            "exact arbitrary-endpoint splice",
        )
        tr = terminating_trace(y, d)
        require(
            word(tr[: len(U)]) == U and tr[len(U)] == endpoint,
            "literal native prefix and endpoint",
        )
        require(max(tr) < max(src) and rec["in_interval"], "whole trace and output cap")
        require(
            canonical_seed(U, d)[1] == power > rec["Z"],
            "power-endpoint certificate rejects this cut",
        )
        if d == 233:
            require(
                rec["target"]
                == [
                    4201,
                    6418,
                    3209,
                    4930,
                    2465,
                    3814,
                    1907,
                    2977,
                    4582,
                    2291,
                    3553,
                    5446,
                    2723,
                ],
                "full cofactor-7 output",
            )
            A, S, Q = data(word(src))
            require(
                Q - A == 24062143 and 1631 * 14753 == Q - A, "complete source divisor"
            )
            require(
                (Q - A) // gcd(Q - A, S) == 233 and rec["Delta"] == 7 * 233,
                "proper conductor and nontrivial target cofactor",
            )


def source_only_join():
    cases = (
        (3, 1, 1, (1, 0, 0, 0), []),
        (3, 71, 31, (26, 25, 80, 2000), []),
        (3, 233, 647, (75, 159, 320, 50880), [983, 1079, 1159, 1223, 1535, 1655, 1907]),
        (3, 13, 283, (384, 284, 56, 15904), [319]),
        (3, -1, 5, (6, 2, 6, 12), []),
        (3, -1, 17, (35, 23, 70, 1610), [5]),
        (5, 1, 13, (26, 14, 42, 588), [17]),
        (5, 1, 17, (19, 10, 36, 360), []),
    )
    for a, d, x, counts, minima in cases:
        summary, certs, _ = basin.join(a, d, x)
        require(
            tuple(summary[key] for key in ("basin_size", "words", "arcs", "pairs"))
            == counts,
            "complete declared source-only family",
        )
        require(sorted(certs) == minima, "all accepted target cycles")
        require(
            summary["with_power_endpoint_seed"] == minima,
            "no claimed enlargement of cycle output set",
        )


def cost_bases_and_controls():
    costs.asymptotic_checks()
    for a, d, x in (
        (3, 1, 1),
        (3, 13, 283),
        (3, 71, 31),
        (3, 149, 667),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
    ):
        costs.check_fixture(a, d, x)


def long_native_certificate():
    for U, d in (("11011010", 1), ("101", 13), ("100", 5), ("10", 1)):
        e, y, c = canonical_seed(U, d)
        desc = symbolic.symbolic_seed(U, d)
        require(
            (desc["e"], desc["seed_bits"], desc["c_exponent"])
            == (e, y.bit_length(), c.bit_length() - 1),
            "explicit/symbolic completion regression",
        )
    d = 149
    src, tgt = cycle(19, d), cycle(667, d)
    require(
        word(src) == "11101001001101111011011111111110010100011010001110101000000",
        "full source word",
    )
    require(
        word(tgt) == "111101101011110010110111100111010110001100", "full target word"
    )
    require(
        (len(src), max(src), len(tgt), max(tgt)) == (59, 58900, 42, 11596),
        "primitive periods and heights",
    )
    graph = costs.small_cycles(2**21, d)
    require(
        sorted((min(v), max(v), len(v)) for v in graph.values())
        == [(19, 58900, 59), (149, 298, 2), (667, 11596, 42)],
        "complete analytic-window graph",
    )
    require(
        [min(v) for v in graph.values() if max(v) < 11596] == [149],
        "no nonalternating target below the normalized-above-one source",
    )
    As, Ss, Qs = data(word(src))
    At, St, Qt = data(word(tgt))
    Ds, Dt = Qs - As, Qt - At
    require(
        (Ds, Ss, Dt, St)
        == (570901691736867965, 72799544583895915, 1856180682775, 8309211512825),
        "both complete word numerators",
    )
    require(
        d * Ss == 19 * Ds and d * St == 667 * Dt and gcd(Ds, Dt) == 745,
        "ordinary native closure at both full divisors",
    )
    require((Ds // gcd(Ds, Ss), Dt // gcd(Dt, St)) == (149, 149), "no unit transfer")
    H = (max(src) - 1).bit_length() - 1
    require(H == 15 and len(tgt) > 2 * H and 1 not in tgt, "long-target hypotheses")
    rec = costs.high_gate(src, tgt, d)
    require(
        (rec["Delta"], rec["J"], rec["h"], rec["Z"])
        == (1856180682775, 53426448592312825, 28783, 667),
        "full maximum-cut certificate",
    )
    require(
        tuple(map(str, rec["interval"])) == ("118072408439/4782969", "29450"),
        "maximum-cut whole phase interval",
    )
    seed = symbolic.symbolic_seed(rec["U"], d)
    require(
        (seed["e"], seed["seed_bits"]) == (1305320146236, 1305320146195),
        "maximum-cut exact canonical cost",
    )
    symbolic.matching_certificates(src, tgt, d)
