"""Recompute the declared constructions; no cached success reports are read."""

from fractions import Fraction as F
from pathlib import Path
import json
import sys

from completion_common import (
    ROOT,
    CASES,
    decode,
    gcd,
    maximum_root,
    neighbors,
    numerator,
    odd_step,
    ph,
    phases,
    primitive,
    require,
)
import anchors
import boundary_checks
import census
import center_edges
import center_groups
import closed_components
import endpoint_completion
import matched_checks
import rank_completion
import reduced_checks
import rounding_checks

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def literal(values, word, m=3, b=1):
    xs = tuple(map(F, values))
    require(len(xs) == len(word) == len(set(xs)), "primitive literal target")
    for i, x in enumerate(xs):
        require(x > 0 and x.numerator % 2 and x.denominator % 2, "positive odd phase")
        require(
            word[i] > 0 and m * x + b == 2 ** word[i] * xs[(i + 1) % len(xs)],
            "every literal row including seam",
        )
    return xs


def check_result(result, xs, m, b):
    require(result["complete"], "finite traversal finished without a resource cutoff")
    rank = len(xs), max(xs)
    for accepted, rows in (
        (True, result["hits"]),
        (False, result.get("rejected", result.get("rejected_cycles", []))),
    ):
        for r in rows:
            ys = literal(r["values"], r["word"], m, b)
            require(
                r["period"] == len(ys) and F(r["maximum"]) == max(ys), "target metadata"
            )
            require(r["conductor"] == ys[0].denominator, "reduced target conductor")
            require(
                xs[0].denominator % ys[0].denominator == 0,
                "source conductor containment",
            )
            good = len(ys) > 1 and (len(ys), max(ys)) < rank
            require(good == accepted, "acceptance against original primitive rank")


def witnesses():
    w = (1,) * 12 + (2, 3, 7)
    xs = phases(w)
    require(xs[0].denominator == 13 * 186793, "retained source conductor")
    require(max(xs) == F(2188171493, 2428309), "retained original maximum")
    center = F(3) / sum(1 / x for x in xs[:3])
    require(
        center == F(11769986857551383056211, 1343058347702358726829),
        "source-only harmonic center",
    )
    require(gcd(xs[0].denominator, 2**8 - 3**5) == 13, "reduced native grid")
    require(neighbors(center, 13) == (F(113, 13), F(115, 13)), "two native neighbors")
    nums = (
        131,
        203,
        311,
        473,
        179,
        275,
        419,
        635,
        959,
        1445,
        1087,
        1637,
        1231,
        1853,
        1393,
    )
    word = (1, 1, 1, 3, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 5)
    ys = literal([F(v, 13) for v in nums], word)
    require(odd_step(F(115, 13), 3, 1)[0] == F(179, 13), "actual seed enters cycle")
    require(
        len(ys) == len(xs) == 15 and sum(word) == sum(w) == 24, "full counts preserved"
    )
    require(max(ys) == F(1853, 13) < max(xs), "full-count prime cancellation and rank")
    center = sum(xs[i] for i in (0, 5, 10)) / 3
    require(
        center == F(370469795, 2428309) and F(1985, 13) in neighbors(center, 13),
        "source-only endpoint-repair seed",
    )
    require(decode(F(1985, 13), 5, 3, 1)[0] == F(493, 13), "actual five-step endpoint")
    literal([F(v, 13) for v in (493, 373, 283, 431, 653)], (2, 2, 1, 1, 2))
    eight = phases(tuple(map(int, "11311213")))
    center = sum(eight[i] for i in (6, 7, 0)) / 3
    require(
        center == F(9631, 699) and neighbors(center, 233)[0] == F(3209, 233),
        "cyclic arithmetic seed",
    )
    target = literal(
        [F(v, 233) for v in (3209, 2465, 1907, 2977, 2291, 3553, 2723, 4201)],
        (2, 2, 1, 2, 1, 2, 1, 2),
    )
    require(
        (len(target), max(target)) < (len(eight), max(eight)),
        "coprime eight-phase repair",
    )
    # A congruence and an integer folded seed do not supply a positive word.
    w = tuple(map(int, "111313"))
    require(
        numerator(w, 3) == 905 and (2 ** sum(w) - 3 ** len(w)) == 295,
        "folded-congruence source",
    )
    require(
        numerator((1, 1, 3), 3) == 19 and numerator((1, 3, 1), 3) == 31,
        "balanced block numerators",
    )
    attainable = {
        numerator((i, j, 5 - i - j), 3) for i in range(1, 4) for j in range(1, 5 - i)
    }
    require(
        attainable == {19, 23, 29, 31, 37, 49}
        and not any(n % 5 == 0 for n in attainable),
        "every integer correction fails the positive (3,5) word cell",
    )
    raw = reduced_checks.raw_fold(tuple(map(int, "111115")), 3, 1)
    require(
        raw["cores"] == [5, 5, 5] and raw["target_q"] == 5 and not raw["admitted"],
        "equal odd cores can introduce a prime",
    )
    # Smaller maximum alone fails the required period-first rank.
    long_values = (
        95,
        259,
        505,
        437,
        193,
        203,
        421,
        187,
        397,
        89,
        125,
        19,
        145,
        167,
        367,
        667,
        1117,
        7,
        127,
        307,
        577,
        491,
        853,
        349,
        5,
        31,
        163,
        361,
        329,
        305,
        287,
        547,
        937,
        761,
        629,
        265,
        257,
        251,
        493,
        107,
        277,
        133,
        79,
        235,
        469,
        205,
        53,
        49,
    )
    scaled = tuple(F(v, 233) for v in long_values)
    long_word = tuple(odd_step(x, 3, 1)[1] for x in scaled)
    literal(scaled, long_word)
    require(
        len(scaled) == 48 and max(scaled) == F(1117, 233) < max(eight),
        "height decrease can raise primitive period",
    )
    require(
        decode(F(2521, 233), 2, 3, 1)[0] == scaled[0], "declared seed reaches period 48"
    )
    eleven = literal(
        (13, 49, 103, 23, 1, 31, 19, 29, 73, 139, 119),
        (1, 1, 4, 7, 1, 3, 2, 1, 1, 2, 5),
        3,
        59,
    )
    six = phases((1, 2, 1, 2, 1, 3), 3, 59)
    require(
        max(eleven) < max(six) and len(eleven) > len(six),
        "ordinary offset height-rank failure",
    )
    require(odd_step(F(3), 3, 59)[0] == 17, "ordinary rank-envelope seed")
    y, word, path = decode(F(3), 30, 3, 59)
    closed = ph.early_cycle(path, y)
    require(
        closed is not None and len(closed[2]) == 6 and max(closed[2]) == 1399,
        "shorter target can have larger maximum",
    )
    require((6, F(1399)) < (11, max(eleven)), "period-first rank repaired")
    boundary_checks.dictionary()
    return "source centers, complete returns, folded-decoder and rank counterexamples"


def incidence():
    window = rounding_checks.check_window(
        tuple(map(F, (7, 11, 17, 13))), (1, 1, 2), 3, 0
    )
    require(
        all(r["lhs"] != r["rhs"] for r in window["comparisons"]),
        "ordinary prefix has no adjacent rounded row",
    )
    rows = [window]
    for w, b in [
        ((1, 2, 2), 5),
        (tuple(map(int, "11311213")), 233),
        ((1, 2, 1, 2, 1, 3), 59),
    ]:
        xs = phases(w, 3, b)
        require(all(x.denominator == 1 for x in xs), "one ordinary offset source")
        rows += [
            rounding_checks.check_window(xs, w, s, i, 3, b)
            for s in (3, 4)
            for i in range(len(xs))
        ]
    require(
        len(rows) == 35 and sum(r["obstruction_applies"] for r in rows) == 11,
        "declared adjacent-level cases",
    )
    for name, w, m, b in CASES:
        r = center_edges.run(w, m, b)
        if name == "eight":
            require(
                [len(t["empty_edge_layers"]) for t in r["tests"]] == [8] * 4
                and not r["combined_lower_cycles"],
                "eight-phase aligned and lag-union failure",
            )
        if name == "retained":
            require(
                [len(t["empty_edge_layers"]) for t in r["tests"]] == [5, 15, 7, 15]
                and not r["combined_lower_cycles"],
                "retained aligned and lag-union failure",
            )
    require(
        decode(F(9), 2, 3, -1)[0] == 19 and maximum_root(2, 3, -1) == 7,
        "positive forcing is essential to endpoint bound",
    )
    return "35 incident identities, all required control layers and signed endpoint failure"


def bounded_censuses():
    for b, d, expected, count, maxima in [
        (31, 12, (12, 131), 5910, [31, 131]),
        (59, 6, (6, 559), 2544, [59, 559, 571, 751, 775, 967, 1399]),
    ]:
        r = census.run(b, d, expected)
        require(r["tested_odd_starts"] == count, "complete bounded-period input range")
        require(
            [max(t["values"]) for t in r["cycles"]] == maxima,
            "complete offset cycle census",
        )
        for t in r["cycles"]:
            literal(t["values"], t["word"], 3, b)
    H = [maximum_root(d, 3, 1) for d in range(1, 18)]
    require(max(H) == F(88068513601, 5077565), "exact J17")
    r = anchors.prove_anchors(int(max(H)), 3, 1, {1})
    require(
        r["complete"]
        and r["tested_anchors"] == 8672
        and r["extra_values"] == 13713
        and r["maximum"] == 9038141,
        "bounded ordinary anchor premise",
    )
    require(
        not anchors.prove_anchors(131, 3, 31, {31})["complete"],
        "offset 31 fails unit anchor premise",
    )
    return "complete offset 31/59 censuses and 8,672 ordinary anchor paths"


def constructors():
    expected = {
        "eight": (575, 1),
        "retained": (32745, 33),
        "terminal31": (80, 0),
        "minus5": (2, 0),
        "minus17": (34, 1),
        "five13": (7, 1),
        "five17": (7, 0),
        "offset59_six": (210, 0),
        "offset59_eleven": (79, 2),
    }
    for name, w, m, b in CASES:
        xs, old, _ = ph.seeds(w, m, b)
        require(len(set(xs)) == len(w), "original source is primitive")
        if min(xs) <= 0:
            require(name.startswith("negative"), "explicit wrong-sign control")
            continue
        starts = {}
        for div in ph.divisors(gcd(len(w), sum(w))):
            d, a = len(w) // div, sum(w) // div
            _, s = center_groups.cyclic_starts(w, m, b, d, a)
            starts.update(s)
            complete = endpoint_completion.run(s, d, m, b, (len(w), max(xs)))
            check_result(complete, xs, m, b)
            baseline = endpoint_completion.run(old[d], d, m, b, (len(w), max(xs)))
            check_result(baseline, xs, m, b)
            endpoint_counts = {
                ("eight", 8): ((169, 1), (77, 0)),
                ("retained", 5): ((207, 7), (135, 7)),
                ("retained", 15): ((4118, 78), (281, 14)),
            }
            if (name, d) in endpoint_counts:
                require(
                    (
                        (complete["visited"], len(complete["hits"])),
                        (baseline["visited"], len(baseline["hits"])),
                    )
                    == endpoint_counts[name, d],
                    "declared endpoint-completion counts",
                )
        B = max([max(xs)] + [maximum_root(r, m, b) for r in range(1, len(w))])
        result = rank_completion.run(starts, xs, m, b, envelope=B)
        check_result(result, xs, m, b)
        require(
            (result["visited"], len(result["hits"])) == expected[name],
            "declared rank-envelope control counts: " + name,
        )
        strict = rank_completion.run(starts, xs, m, b)
        check_result(strict, xs, m, b)
        pooled = {}
        for s in old.values():
            pooled.update(s)
        check_result(rank_completion.run(pooled, xs, m, b), xs, m, b)
        check_result(rank_completion.run(pooled, xs, m, b, envelope=B), xs, m, b)
        for mode in ("cyclic", "height", "all"):
            refined = center_groups.run(w, m, b, mode)
            for branch in refined["branches"]:
                check_result(branch, xs, m, b)
            support_counts = {
                "eight": {"cyclic": (75, 1), "height": (52, 0), "all": (422, 1)},
                "retained": {
                    "cyclic": (300, 15),
                    "height": (261, 15),
                    "all": (10613, 324),
                },
            }
            if name in support_counts:
                require(
                    (
                        sum(t["visited"] for t in refined["branches"]),
                        sum(len(t["hits"]) for t in refined["branches"]),
                    )
                    == support_counts[name][mode],
                    "declared root-refinement support comparison",
                )
    w = tuple(map(int, "111312231413"))
    xs = phases(w, 3, 31)
    r = endpoint_completion.run(
        {x: dict(seed=str(x)) for x in xs}, 11, 3, 31, (12, max(xs))
    )
    check_result(r, xs, 3, 31)
    require(
        any(h["kind"] == "endpoint_cycle" and h["period"] == 12 for h in r["rejected"]),
        "endpoint loop can exceed prefix length",
    )
    require(
        min(sum((w + w)[i : i + 11]) for i in range(12)) >= 19,
        "all endpoint arrows have positive roots",
    )
    return "full literal completion, native support searches and original-rank controls"


def windows():
    from sympy import Matrix

    sys.path.insert(
        0,
        str(
            ROOT
            / "wiki/research/g0_cycles/higher_support_literal_descent/source_lattices/evidence"
        ),
    )
    from util.common import prefix
    from util.lifts import verify_actual

    w = (1,) * 12 + (2, 3, 7)
    K = len(w)
    S = prefix(w)
    X = phases(w)
    matrix = Matrix(K, K, lambda j, t: F(2) ** S(j - t))
    inv = matrix.inv()
    expected = [
        F(21365089328155563750355838430727505, 10384593717069655257060992658440192),
        F(4883273315622928382843, 1494186269970473680896),
    ]
    box = F(19571675527308097573489, 503677990982184994989)
    for i, row in enumerate(json.loads((ASSETS / "windows.json").read_text()).values()):
        v = tuple(row["word"])
        c = row["carries"]
        H = prefix(v)
        U = Matrix([F(3) ** c[j] * F(2) ** H(j - c[j]) for j in range(K)])
        B = [F(x) for x in inv * U]
        r = verify_actual(w, v, 3, 1, B, c)
        require(
            min(B) > 0 and r["coefficient_local"] and r["rank_down"],
            "positive coefficient-local literal window",
        )
        require(max(map(F, r["E"])) == expected[i] < 12, "exact window error bound")
        require(
            F(r["target_max"]) == F((540937673, 182087333)[i], 2428309)
            and r["source_q"] == r["target_q"] == 2428309,
            "literal target maximum and full conductor",
        )
        require(max(c) - min(c) == (80, 49)[i], "declared carry span")
        means = [
            sum(B[t] * F(2) ** S(j - t) * X[(j - t) % K] for t in range(K))
            / sum(B[t] * F(2) ** S(j - t) for t in range(K))
            for j in range(K)
        ]
        require(max(means) > box, "correlated certificate lies outside excluded box")
    data = json.loads(
        (
            ROOT
            / "wiki/research/g0_cycles/higher_support_literal_descent/source_lattices/evidence/assets/lifts.json"
        ).read_text()
    )
    row = next(r for r in data if r["label"] == "eight_coefficient_local_span13")
    # The held owner validates this input as well; replay the actual target here.
    cert = row["certificate"]
    r = verify_actual(
        tuple(row["source"]),
        tuple(cert["target"]),
        row["m"],
        row["b"],
        list(map(F, cert["B"])),
        cert["carries"],
    )
    require(
        r["rank_down"] and max(map(F, r["E"])) == F(451249, 131072) < 12,
        "eight-phase target also has positive windows",
    )
    return "two correlated certificates beyond the excluded box and the eight-phase coupling"


def population_checks():
    data = json.loads((ASSETS / "populations.json").read_text())
    words = list(map(tuple, data["reduced_sources"]))
    require(len(set(words)) == len(words), "distinct declared reduced-source inputs")
    for w in words:
        K, A = len(w), sum(w)
        q = phases(w)[0].denominator
        D = 2**A - 3**K
        require(
            3 < K <= 13
            and A < 2 * K
            and 0 < q < D
            and q <= 10000
            and primitive(w) == K,
            "declared reduced-source input domain",
        )
    require(
        len({(tuple(r["w"]), r["b"]) for r in data["offset_sources"]}) == 107,
        "distinct declared offset inputs",
    )
    for r in data["offset_sources"]:
        w = tuple(r["w"])
        K = len(w)
        b = r["b"]
        require(
            4 <= K <= 10
            and sum(w) < 2 * K
            and 0 < b < 700
            and b % 2 == 1
            and primitive(w) == K
            and phases(w)[0].denominator == b
            and all(x.denominator == 1 for x in phases(w, 3, b)),
            "declared ordinary offset-source input domain",
        )
    rows = [reduced_checks.analyze(tuple(w)) for w in data["reduced_sources"]]
    s = reduced_checks.summary(rows)
    for key, value in dict(
        sources=781,
        reducible=329,
        coprime=452,
        raw_equal_cores=12,
        raw_admitted=6,
        target_cell_available=130,
        balanced=164,
        trace_admitted=44,
        refine_any_cell=130,
        refine_available_miss=0,
    ).items():
        require(s[key] == value, "declared reduced-population count: " + key)
    offsets = [
        reduced_checks.analyze(tuple(r["w"]), 3, r["b"]) for r in data["offset_sources"]
    ]
    s = reduced_checks.summary(offsets)
    for key, value in dict(
        sources=107,
        reducible=40,
        target_cell_available=25,
        raw_admitted=3,
        balanced=23,
        trace_admitted=7,
        refine_any_cell=29,
        refine_without_original_cell=4,
    ).items():
        require(s[key] == value, "declared offset-population count: " + key)
    selected = []
    other = 0
    seeds = set()
    for w in map(tuple, data["reduced_sources"]):
        r = boundary_checks.minimum_test(w, 3, 1, False)
        if r["deleted"] == 1:
            selected.append(r)
            seeds.update(map(F, r["seeds"]))
        else:
            other += 1
    require(
        len(selected) == 702 and other == 79 and seeds == {F(1), F(3), F(5)},
        "minimum-complement population",
    )
    for n in seeds:
        boundary_checks.unit_small_orbit(int(n))
    return "781 declared reduced sources and 107 declared offset sources"


def random_comparison():
    data = json.loads((ASSETS / "populations.json").read_text())["offset_sources"]
    result = []
    bad_sources = 0
    bad_seeds = 0
    for row in data:
        w = tuple(row["w"])
        b = row["b"]
        xs, starts, _ = ph.seeds(w, 3, b)
        sel = matched_checks.evaluate(xs, starts, 3, b)
        _, details = matched_checks.matched(xs, starts, w, 3, b, 0)
        bad = 0
        for trial in range(3):
            old = matched_checks.old_randomizer(trial)(xs, starts)
            for k, s in old.items():
                Q, h = details[k]["Q"], details[k]["h"]
                bad += sum(
                    (Q * y / h).denominator != 1 or (Q * y / h).numerator % 2 == 0
                    for y in s
                )
        bad_sources += bool(bad)
        bad_seeds += bad
        controls = []
        for trial in range(20):
            s, _ = matched_checks.matched(xs, starts, w, 3, b, trial)
            controls.append(matched_checks.evaluate(xs, s, 3, b))
        result.append((len(w), sel, controls))
    require(
        (bad_sources, bad_seeds) == (38, 1078),
        "denominator-only controls violate native lattice",
    )
    for label, expected_selector, expected_sum in [
        ("all", 84, 1721),
        ("full", 84, 1720),
        ("reduced", 29, 576),
    ]:

        def hit(r, K):
            return any(
                z["hit"]
                for k, z in r.items()
                if label == "all"
                or (label == "full" and k == K)
                or (label == "reduced" and k < K)
            )

        require(
            sum(hit(s, K) for K, s, _ in result) == expected_selector,
            "matched selector count " + label,
        )
        counts = [sum(hit(c[t], K) for K, _, c in result) for t in range(20)]
        require(sum(counts) == expected_sum, "matched random total " + label)
        if label == "all":
            require(min(counts) == 83 and max(counts) == 89, "matched random range")
        require(
            not any(hit(s, K) and not any(hit(v, K) for v in c) for K, s, c in result),
            "no selector-only source in twenty matched trials",
        )
    return "20 matched-lattice trials; no inference to uniform ordinary nonemptiness"


def component_calibration():
    count = 0
    largest = 0
    for m, b in [(3, b) for b in range(1, 502, 2)] + [(5, 1), (3, -1)]:
        for d in range(2, 25):
            r = closed_components.run(m, b, d, 2001, 30000)
            require(
                r["complete"] and not r["traps"],
                "finite root-only component calibration",
            )
            largest = max(largest, r["visited"])
            count += 1
    require(count == 5819 and largest == 3520, "declared calibration ranges")
    return (
        "5,819 finite root-only cases; the universal closed-component input stays open"
    )
