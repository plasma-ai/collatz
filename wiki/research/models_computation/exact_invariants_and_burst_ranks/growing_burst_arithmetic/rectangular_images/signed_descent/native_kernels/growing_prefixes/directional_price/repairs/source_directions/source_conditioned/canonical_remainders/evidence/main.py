"""Replay the exact canonical-source finite tests.

Full mode recomputes all binary survivor minima through length 20. Quick
mode recomputes minima through length 12 and replays all 80 retained paths;
the remaining polynomial, inverse, native and cycle checks are unchanged.
Only integer/rational values are compared. No infinite exclusion is tested.
"""
from fractions import Fraction
from pathlib import Path
import json
import sys

from tools import Checker, evidence_parser
from util.common import need, exact_part
from util import checks, repairs, paired_inverse, reduce_pair, native_canonical

ASSETS = Path(__file__).resolve().parent / "assets"
DOMAINS = [(9, 8, None), (243, 128, None), (243, 128, (106, 115)),
           (2187, 2048, (0, 139))]


def read(name):
    return json.loads((ASSETS / (name + ".json")).read_text())


def same(actual, expected, message):
    need(exact_part(actual) == exact_part(expected), message)


def algebra():
    need(checks.involution_checks() == 1536, "Full involution and degree-clearance grid")
    need(checks.affine_checks() == 18, "Full two-scale substitution grid")
    need(checks.mahler_checks() == [[3, 2, 5], [9, 8, 17], [243, 128, 371]],
         "Exact integer row-length minima in the declared grid")


def survivors(quick):
    depth = 12 if quick else 20
    for p, q, coset in DOMAINS:
        name = f"survivors_{p}_{q}_" + ("full" if coset is None else "coset")
        saved = read(name)
        need([r["n"] for r in saved["rows"]] == list(range(1, 21)),
             "Exactly twenty retained minima per domain")
        fresh = checks.least_survivors(p, q, depth, coset)
        expected = dict(saved, rows=saved["rows"][:depth])
        same(fresh, expected, "Exhaustive binary residue minima and paid repetitions")
        for row in saved["rows"]:
            y = row["y"]
            ys, word = checks.path(y, p, q)
            need(y > 0 and len(word) >= row["n"], "Positive actual survivor")
            need("".join(map(str, word)) == row["word"] and
                 len(word) == row["survival"] and ys[-1] == row["endpoint"],
                 "Full exact retained path and its first failure")
            if coset is not None:
                need(y % coset[1] == coset[0], "Native coset")
            need(Fraction(row["best_repetition_ratio"]) <= 1,
                 "Retained repetitions do not beat the source budget")


def source_repairs():
    banks, ideals, inverses = [], [], []
    for name in ["survivors_9_8_full", "survivors_243_128_coset",
                 "survivors_2187_2048_coset"]:
        data = read(name)
        p, q = data["p"], data["q"]
        for row in data["rows"]:
            banks.append(dict(p=p, n=row["n"],
                              **repairs.native(row["y"], p, list(map(int, row["word"])))))
        choice = next(row for row in reversed(data["rows"])
                      if row["n"] >= 8 and row["word"][1] == "1")
        word = list(map(int, choice["word"]))
        ideals.append(repairs.nonlinear_test(p, q, choice["y"], word[:8]))
        inverses.append(repairs.positive_inverse(p, q, choice["y"], word))
    y, word = 2, []
    for _ in range(20):
        e = y % 2
        word.append(e)
        y = (3*y + e)//2
    inverses.append(repairs.positive_inverse(3, 2, 2, word))
    result = dict(native_banks=banks, nonlinear_quotients=ideals,
                  positive_inverses=inverses,
                  distance_counterexamples=repairs.distance_checks(),
                  actual_cycle_controls=repairs.cycle_checks())
    same(result, read("repairs"), "Complete banks, nonlinear quotients, inverses and controls")


def complementary_and_canonical():
    inputs = read("repairs")["positive_inverses"]
    need([(r["p"], r["q"], r["M"]) for r in inputs] ==
         [(9, 8, 20), (243, 128, 17), (2187, 2048, 19), (3, 2, 20)],
         "Full paired-inverse test domain")
    pairs = [paired_inverse.test(row) for row in inputs]
    same(pairs, read("paired_inverse"), "Exact complementary gcd, Bezout lift and full primitive bill")
    reduced = [reduce_pair.test(row, list(map(int, source["word"])))
               for row, source in zip(pairs, inputs)]
    same(reduced, read("reduced_pair"), "Canonical monomial direction and all denominator/content charges")


def native_tests():
    cases = [(27, 24, 3, 1), (837799, 80, 3, 1), (2**20-1, 24, 3, 1),
             (5, 24, 3, -1), (17, 24, 3, -1), (1, 24, 5, 1), (13, 24, 5, 1)]
    results = [native_canonical.test(*case) for case in cases]
    for r in [2, 4, 8]:
        source, guard = native_canonical.short_source(r)
        row = native_canonical.test(source, 72)
        row["primitive_short_chain"] = guard
        results.append(row)
    same(results, read("native_canonical"), "Full original native rows, Gamma, prices and affine-cycle degree failures")


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    legs = [("polynomial involution, affine restriction and integer row length", algebra),
            ("binary residue minima and paid repetition scope", lambda: survivors(args.quick)),
            ("integer banks, nonlinear ideal and positive inverse", source_repairs),
            ("complementary saturation and canonical full-precision reduction", complementary_and_canonical),
            ("native windows, primitive short chains, Mersenne and affine controls", native_tests)]
    for label, fn in legs:
        try:
            fn()
            checker.check(label, True)
        except Exception as exc:
            checker.check(label, False, str(exc))
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
