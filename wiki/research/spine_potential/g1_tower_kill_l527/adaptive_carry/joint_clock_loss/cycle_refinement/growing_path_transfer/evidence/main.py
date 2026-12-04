"""Exact finite checks for cycle-to-path transfer and binomial constructions.

Default coverage: all 36 finite bank graphs, eight constant-multiplier
unit-toll cycles, 556 constant-toll cycles, a 256-edge integer path and its
canonical closers, seven retained generalized cycles, ten smooth sums,
and the full stated binomial menus. Quick mode omits the graph upper bounds
and the large nonaligned menus; it still replays every saved cycle witness.
No absence claim outside the finite bank graphs or infinite-path conclusion
is certified by this program. All mathematical comparisons use integers or
fractions; displayed decimal cycle means are not used as certificates.
"""

import json
import re
from fractions import Fraction
from math import gcd
from pathlib import Path

from util.boxes import build, howard, prune
from util.families import (
    CYCLES,
    aligned_families,
    cycle_replay,
    membership_and_unaligned,
    require,
    saved_path,
    small,
    unit_edge,
    val,
)

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def read(name):
    return json.loads((HERE / "assets" / name).read_text())


def check_signed_cycle(edges, q, sign):
    es = [{k: int(v) for k, v in edge.items()} for edge in edges]
    require(bool(es), "nonempty cycle")
    total_d = sum(e["D"] for e in es)
    total_k = sum(e["K"] for e in es)
    bank = es[0]["m"]
    prefix = q**total_d * bank
    a, b = 0, total_d
    for i, edge in enumerate(es):
        m, n, d, k, c = (edge[key] for key in ("m", "n", "D", "K", "C"))
        unit_edge(m, n, d, k, c, q, sign)
        require(n == es[(i + 1) % len(es)]["m"], "adjacent banks and exact return")
        b -= d
        prefix += sign * (1 << a) * q**b * c
        a += k
        require(prefix == (1 << a) * q**b * n, "signed prefix identity")
    require(prefix == (1 << total_k) * bank, "last prefix returns to its source")
    return es


def check_boxes(rows, full):
    expected_domain = {
        (q, s, h, 60, m)
        for q, s in ((3, 1), (3, -1), (5, 1))
        for h in (1, 2, 3, 4)
        for m in (1000, 10000, 100000)
    }
    require(len(rows) == len(expected_domain) == 36, "36 distinct finite boxes")
    require(
        {tuple(row[k] for k in ("q", "s", "h", "Dmax", "M")) for row in rows}
        == expected_domain,
        "full finite-box parameter domain",
    )
    nonempty = 0
    for row in rows:
        q, sign, h, dmax, limit = (row[k] for k in ("q", "s", "h", "Dmax", "M"))
        if "cycle" in row:
            es = check_signed_cycle(row["cycle"], q, sign)
            require(
                all(
                    h <= e["D"] <= dmax and e["K"] >= h and max(e["m"], e["n"]) <= limit
                    for e in es
                ),
                "witness inside its box",
            )
            bound = Fraction(row["maximum_average_K"])
            require(
                Fraction(sum(e["K"] for e in es), len(es)) == bound,
                "full witness attains the claimed rational mean",
            )
            nonempty += 1
        if not full:
            continue
        _, adj = build(q, sign, h, dmax, limit)
        alive = prune(adj)
        if row.get("acyclic"):
            require(not any(alive), "iterated sink deletion certifies no cycle")
            continue
        require(any(alive), "nonempty recurrent graph")
        eta, _, bias = howard(adj, alive)
        require(max(eta.values()) == bound, "upper bound equals saved attaining mean")
        edge_count = 0
        for v, edges in enumerate(adj):
            if not alive[v]:
                continue
            for u, k, _ in edges:
                if not alive[u]:
                    continue
                require(eta[v] >= eta[u], "gain is nonincreasing on every live edge")
                if eta[v] == eta[u]:
                    require(k - eta[v] + bias[u] <= bias[v], "exact bias inequality")
                edge_count += 1
        require(edge_count == row["certificate_edges"], "all live edges checked")
    require(nonempty == 15, "15 optimizing witnesses and 21 acyclic boxes")


def check_catalogues():
    unit = read("unit_toll_cycles.json")
    require(
        (unit["X0"], unit["CAP"], unit["search_period_cap"]) == (3000000, 200, 100000),
        "declared unit-toll discovery window",
    )
    count = 0
    require(len(unit["cycles"]) == 24, "three controls at eight constant depths")
    for key, rows in unit["cycles"].items():
        match = re.fullmatch(r"q([35])s(-?1)d([1-8])", key)
        require(match is not None, "constant-multiplier parameters")
        q, sign, d = map(int, match.groups())
        require((q, sign) in ((3, 1), (3, -1), (5, 1)), "natural control domain")
        for row in rows:
            orbit, clocks = row["orbit"], row["Ks"]
            require(
                len(orbit) == len(clocks) == row["t"],
                "full orbit, not a truncated prefix",
            )
            es = [
                {
                    "m": m,
                    "n": orbit[(i + 1) % len(orbit)],
                    "D": d,
                    "K": clocks[i],
                    "C": 1,
                }
                for i, m in enumerate(orbit)
            ]
            check_signed_cycle(es, q, sign)
            require(
                sum(clocks) == row["N"]
                and d * len(orbit) == row["D"]
                and min(clocks) == row["minK"]
                and min(orbit) == row["min"],
                "exact cycle parameters",
            )
            require(
                row["min"] <= unit["X0"] and max(orbit) <= 1 << unit["CAP"],
                "cycle lies in the stated search window",
            )
            count += 1
    require(count == 8, "eight complete constant-multiplier cycles")

    data = read("constant_toll_cycles.json")
    require(
        (data["X0"], data["CAP"], data["DMAX"], data["CMAX"], data["search_period_cap"])
        == (2000, 100, 14, 255, 4000),
        "declared constant-toll discovery window",
    )
    rows = data["cycles"]
    require(len(rows) == 556, "556 constant-toll witnesses")
    seen_cycles, nontrivial_periods = set(), []
    for row in rows:
        d, c, source, period = (row[k] for k in ("d", "c", "min", "t"))
        require(
            1 <= d <= data["DMAX"] and 1 <= c <= data["CMAX"] and gcd(c, 6) == 1,
            "depth and natural-unit toll domain",
        )
        require(
            1 <= source <= data["X0"] and 1 <= period <= data["search_period_cap"],
            "minimum and period domain",
        )
        signature = d, c, source
        require(signature not in seen_cycles, "distinct constant-toll cycle")
        seen_cycles.add(signature)
        m, edges, banks = source, [], set()
        for _ in range(period):
            require(m not in banks, "declared period is primitive")
            banks.add(m)
            y = 3**d * m + c
            k = val(y, 2)
            n = y >> k
            edges.append({"m": m, "n": n, "D": d, "K": k, "C": c})
            m = n
        require(m == source, "exact return from the saved minimum")
        check_signed_cycle(edges, 3, 1)
        n_total = sum(e["K"] for e in edges)
        require(
            n_total == row["N"]
            and min(e["K"] for e in edges) == row["minK"]
            and min(banks) == source
            and max(banks) <= 1 << data["CAP"],
            "saved cycle parameters",
        )
        if period > 1:
            require(
                c ** (100 * period) > 1 << (99 * n_total),
                "negative mean for each saved nontrivial cycle",
            )
            nontrivial_periods.append(period)
    require(
        len(nontrivial_periods) == 391 and max(nontrivial_periods) == 89,
        "stated nontrivial catalogue coverage",
    )


def check_smooth_sums():
    rows = read("order_free_sums.json")
    require(
        {(row["q"], row["N"]) for row in rows}
        == {(q, n) for q in (3, 5) for n in (50, 100, 200, 400, 800)}
        and len(rows) == 10,
        "ten exact order-free examples",
    )
    for row in rows:
        q, n, d = row["q"], row["N"], row["D"]
        terms = [int(u) for u in row["terms"]]
        require(
            len(terms) == row["t"] and len(set(terms)) == len(terms),
            "distinct positive summands",
        )
        require(
            d >= 1 and sum(terms) == (1 << n) - q**d > 0, "exact smooth decomposition"
        )
        for u in terms:
            require(u > 0, "positive summand")
            for prime in (2, q):
                while u % prime == 0:
                    u //= prime
            require(u == 1, "no prime factor outside the smooth set")


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    rows = read("unit_toll_boxes.json")
    check_boxes(rows, full=not args.quick)
    checker.check(
        "all complete finite-box witnesses"
        if args.quick
        else "36 finite graphs: exact upper bounds and full attaining cycles or acyclicity",
        True,
    )
    check_catalogues()
    checker.check(
        "eight unit-toll and 556 constant-toll found cycles; no catalogue absence inference",
        True,
    )
    cycles = cycle_replay()
    require(
        [row["fails"] for row in cycles] == [0, 0, 1, 1, 8, 10, 20],
        "pointwise-floor failures of the seven retained cycles",
    )
    for row in json.loads(CYCLES.read_text()):
        es = check_signed_cycle(row["edges"], row["q"], row["sign"])
        d, n, m = sum(e["D"] for e in es), sum(e["K"] for e in es), es[0]["m"]
        for repeats in (1, 2, 4, 8):
            toll = row["sign"] * m * ((1 << (repeats * n)) - row["q"] ** (repeats * d))
            unit_edge(m, m, repeats * d, repeats * n, toll, row["q"], row["sign"])
            require(
                small(toll, repeats * n) == (len(es) == 5 and repeats == 1),
                "complete composed toll, with its pointwise floor tested again",
            )
    checker.check(
        "signed prefixes, floors and composed tolls for all seven retained cycles", True
    )
    path = saved_path()
    require(
        len(path) == 256 and sum(row["closing_passes_floor"] for row in path) == 6,
        "256 canonical closers, six passing and 250 failing the floor",
    )
    require(
        path[0]["closing_K"] == 32 and path[0]["closing_C"] == "1644200653",
        "exact small closing counterexample",
    )
    require(path[-1]["closing_K"] == 6218, "last closing exponent")
    unit_edge(1, 5, 2, 4, 71)
    require(not small(71, 4), "paid entry need not preserve the floor")
    unit_edge(1, 1, 2, 4, 7)
    require(small(7, 4), "legal nonaligned bank-one counterexample")
    checker.check(
        "fixed-source finite path, its growth envelope and exact transfer counterexamples",
        True,
    )
    expected = read("family_tests.json")
    require(
        aligned_families() == expected["aligned"],
        "complete aligned menus for three control domains",
    )
    checker.check("all aligned binomial edges with a,D at most 256", True)
    if args.quick:
        print(
            "REDUCED COVERAGE: graph upper certificates and nonaligned/intersection menus omitted."
        )
    else:
        require(
            membership_and_unaligned() == expected["reservoirs"],
            "complete nonaligned and switching menus",
        )
        checker.check(
            "nonaligned menus and exact family intersections in their stated finite windows",
            True,
        )
    check_smooth_sums()
    checker.check(
        "ten exact order-free smooth decompositions, including natural-five controls",
        True,
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
