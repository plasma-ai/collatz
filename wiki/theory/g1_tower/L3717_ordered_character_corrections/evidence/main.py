"""Replay complete ordered-character corrections and exact source witnesses.

From the repository root: uv run --no-sync python
wiki/theory/g1_tower/L3717_ordered_character_corrections/evidence/main.py

Full finite coverage also runs with --quick. Allow two minutes, one thread,
and 4 GiB. Uses exact integers and fractions, writes nothing, and does not
test a cofinal H1 estimate. Assertions needed for failure survive python -O.
"""

from collections import defaultdict
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))

from corrections import finite_approx, fit, recursion, resolvent
from moment_arithmetic import full_moments, zero_time_weight
from polynomials import checker, mul, norm, orbit, positive_weight, require
from source_checks import ratio_test, word_tests


def source_identities():
    checked = 0
    for a, c in [(3, 1), (3, -1), (5, 1)]:
        for n in range(1, 31):
            for length in range(1, 13):
                xs = orbit(n, a, c, length)
                ys = [(a - 2) * x + c for x in xs]
                if min(ys) <= 0:
                    continue
                graph = {(t, Q(y)): 1 for t, y in enumerate(ys)}
                q = {(0, Q(1)): 1, (1, Q(a, 2)): -1}
                g = mul(q, graph)
                expected = defaultdict(int, {(0, Q(ys[0])): 1})
                for t in range(1, length):
                    if xs[t - 1] % 2 == 0:
                        expected[t, Q(ys[t])] += 1
                        expected[t, Q(a * ys[t - 1], 2)] -= 1
                expected[length, Q(a * ys[-1], 2)] -= 1
                expected = {key: v for key, v in expected.items() if v}
                require(
                    g == expected, "full ordinary reset identity, terminal included"
                )
                m = sum(x % 2 == 0 for x in xs[:-1])
                e = norm(q) + norm(g)
                require(e == 4 + 2 * m, "exact ordinary reset energy")
                if len(set(xs)) == length:
                    lam = zero_time_weight([q, g])
                    require(lam.pop(Q(1)) == e, "complete zero-time mean")
                    require(
                        sum(v * v for v in lam.values()) == 2 * m,
                        "distinct source reset variance",
                    )
                labels = [(a - 2) * x + c if x % 2 else (a - 2) * x for x in xs]
                switch = {(t, Q(y)): 1 for t, y in enumerate(labels)}
                qs = mul(q, {(0, Q(1)): 1, (1, Q(1, 2)): -1})
                changes = sum(x % 2 != y % 2 for x, y in zip(xs, xs[1:]))
                require(
                    norm(qs) + norm(mul(qs, switch)) == 8 + 4 * changes,
                    "complete switching reset energy",
                )
                checked += 1
    require(checked == 974, "complete declared positive-character source domain")

    xs = orbit(97, N=12)
    graph = {(t, Q(x + 1)): 1 for t, x in enumerate(xs)}
    q = {(0, Q(1)): 1, (1, Q(3, 2)): -1}
    cb = positive_weight([graph])
    counts = [
        cb.get((3, Q(8, 21)), 0),
        cb.get((2, Q(16, 63)), 0),
        cb.get((4, Q(4, 7)), 0),
    ]
    require(counts == [3, 1, 5], "mixed-block unsigned counts")
    require(
        positive_weight([mul(q, graph)]).get((3, Q(8, 21)), 0) == 0,
        "signed mixed-block cancellation",
    )

    for n, a, c, period in [(5, 3, -1, 3), (13, 5, 1, 7)]:
        for length in range(1, 4 * period + 1):
            xs = orbit(n, a, c, length)
            for switching in [False, True]:
                labels = [
                    (a - 2) * x + c if not switching or x % 2 else (a - 2) * x
                    for x in xs
                ]
                graph = {(t, Q(y)): 1 for t, y in enumerate(labels)}
                q = {(0, Q(1)): 1, (period, Q(1)): -1}
                require(
                    norm(q) + norm(mul(q, graph)) <= 2 + 2 * period,
                    "complete periodic control including short cuts",
                )
    return checked


def main():
    evidence_parser(__doc__).parse_args()
    print("Full declared finite domain; --quick has the same coverage.")
    expected = json.loads((HERE / "assets/cases.json").read_text())
    require(
        [len(expected[k]) for k in ["fits", "recursion", "resolvent", "approximants"]]
        == [30, 2, 4, 5],
        "fixture coverage",
    )
    for row in expected["fits"]:
        keys = ["n", "N", "a", "c", "switching", "mode", "level"]
        actual = fit(**{key: row[key] for key in keys})
        for key in ["energy", "h_norm"]:
            require(Q(actual[key]["exact"]) == Q(row[key]), f"complete fit {key}")
        for key in [
            "columns",
            "h_time_zero_terms",
            "h_terms",
            "direct_product_checked",
        ]:
            require(actual[key] == row[key], f"fit witness {key}")
    actual = recursion(3, 6, 2)
    for row, result in zip(expected["recursion"], actual):
        for key in ["energy_before", "energy_after", "h_norm"]:
            require(Q(result[key]["exact"]) == Q(row[key]), f"recursion {key}")
        for key in ["h_terms", "g_terms", "alpha"]:
            require(result[key] == row[key], f"recursion witness {key}")
    for row in expected["resolvent"]:
        result = resolvent(
            row["n"], row["N"], row["a"], row["c"], len(row["energy_upper"])
        )
        require(
            result["weighted_moments"] == row["weighted_moments"],
            "full weighted moments",
        )
        for actual, expected_bound in zip(result["bounds"], row["energy_upper"]):
            require(
                Q(actual["complete_energy_upper"]["exact"]) == Q(expected_bound),
                "exact growing matrix deficit certificate",
            )
    for row in expected["approximants"]:
        result = finite_approx(**{k: row[k] for k in ["n", "N", "a", "c", "switching"]})
        for key in ["e", "B", "K", "L", "C", "eta_squared", "beta"]:
            require(result[key] == row[key], f"finite approximant {key}")
        for key in ["rational_H_energy_upper", "normalized_degree_two_energy"]:
            require(Q(result[key]["exact"]) == Q(row[key]), f"finite full energy {key}")

    # Independent moment expansion checks the scalar identities used by the fits.
    for n, length, a, c in [
        (3, 6, 3, 1),
        (27, 12, 3, 1),
        (65535, 23, 3, 1),
        (5, 24, 3, -1),
        (13, 28, 5, 1),
    ]:
        xs = orbit(n, a, c, length)
        graph = {(t, Q((a - 2) * x + c)): 1 for t, x in enumerate(xs)}
        q = {(0, Q(1)): 1, (1, Q(a, 2)): -1}
        g = mul(q, graph)
        moments, _ = full_moments(q, graph)
        e, m2, m3 = moments[1:]
        p = positive_weight([q, g])
        p.update({(0, r): v for r, v in zero_time_weight([q, g]).items() if r > 1})
        require(2 * norm(p) == m2 - e * e, "quadratic full-weight identity")
        require(
            6 * (norm(mul(q, p)) + norm(mul(g, p))) == 2 * m3 - 3 * e * m2 + e**3,
            "cubic full-weight identity",
        )
    count = source_identities()
    scopes = json.loads((HERE / "assets/scope_cases.json").read_text())
    require(
        word_tests() == scopes["words"],
        "all declared staircase and sparse-gap witnesses",
    )
    require(
        ratio_test() == scopes["ratio_first_test"],
        "complete long-run mixed-ratio first test",
    )
    print(
        f"Replayed 30 Gram fits, two recursive steps, four moment matrices, five finite "
        f"approximants and {count} source prefixes, plus periodic and word-scope controls."
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
