"""Check exact context-carry witnesses and all declared finite domains.

Full command: uv run --no-sync python -O <this file>, from any directory.
Dependencies: the repository tools harness and Python standard library.
All arithmetic deciding a check is integer or Fraction arithmetic. No cached
result is read. The full mode checks the short-period induction, both block
catalogs, all stated mean graphs and all controls. --quick checks selected
witnesses only; it does not warrant the finite exclusion or census clauses.
Neither mode proves the open selector or verifies the published Rhin theorem.
"""

import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))

import carry_fates
import context_refinement
import finite_replay
import first_test
import five_switch
import guarded_delay
import mean_graph
import raw35_replay
import raw_refinement
import relation_selection
import short_period
from core import need


def finite_witnesses():
    r = finite_replay.main()
    need(r["raw_tall"]["first_depth"] == 294, "raw first nonzero parent depth")
    need(all(Fraction(v) < Fraction(1, 10**148)
             for v in r["raw_tall"]["core_ratios"]), "tiny tall carry")
    q = context_refinement.main()
    need(q["terminal_depth"] == 122, "normalized context delay")
    d = raw_refinement.examples()
    for length in [0, 1, 2, 6, 20, 100]:
        need(d[f"delay{length}"]["first_depth"] == length + 1,
             "delayed first nonzero parent")
    need(d["nonbinary"]["first_depth"] == 3 and
         all(Fraction(v) < Fraction(6, 10**8)
             for v in d["nonbinary"]["core_ratios"]), "nonbinary prefix repair")
    m = mean_graph.charged_mean()
    need(m["word"] == [2, 2, 2, 2, 1, 2, 1, 3], "literal mean prefix")
    need(m["states"][0] == 2771727664692551 and
         m["states"][-1] == 610330567347407 and
         m["source_min"] == 795087143808265, "exact mean hull-exit witness")


def short_pairs():
    data = first_test.main()
    r = data[0]
    need(r["distinct_seeds"] == 70 and len(r["links"]) == 136,
         "entire short pair domain")
    need(r["counts"] == {"subunit": 59, "lower": 9, "same_or_higher": 2},
         "short pair fates")
    need(all("unresolved" not in v["counts"] for v in data), "all pair paths resolved")
    by_pair = {tuple(p): s for s in r["seeds"] for p in s["pairs"]}
    need(tuple(by_pair[3, 14]["loop_rank"]) == (40, 28) and
         tuple(by_pair[2, 12]["loop_rank"]) == (10, 6), "named pair cycles")


def catalog():
    r = raw_refinement.search(10, 6)
    need(r["tested"] == 12627, "complete canonical 10,16 catalog")
    r = carry_fates.main()
    need(r["counts"] == {"subunit": 12616, "lower": 11} and
         r["distinct_orbits"] == 5323, "complete smaller-catalog fates")
    need(r["split_counts"] == {"balanced": 12488, "charged": 139},
         "charged and balanced counts")
    need(r["split_maxima"]["balanced"]["ratio"] == "1581773885/7781751697" and
         r["split_maxima"]["charged"]["ratio"] == "214813/6487",
         "separate split maxima")
    r = raw_refinement.search(12, 8)
    need(r["tested"] == 86152, "complete canonical 12,20 catalog")
    need(min(map(Fraction, r["worst"]["core_ratios"])) == Fraction(3574789, 517135),
         "larger-catalog maximum")
    need(min(map(Fraction, r["bad"]["core_ratios"])) == Fraction(1512949, 517135) and
         r["bad_fate"]["kind"] == "subunit" and r["bad_fate"]["time"] == 23,
         "larger-catalog selected repair only")


def delay():
    r = guarded_delay.main()
    need((r["L"], r["K"], r["A"], r["first_defect_depth"]) ==
         (679, 831216, 1317452, 207795), "compressed guarded source domain")
    need((r["source_c_bits"], r["source_G_bits"], r["max_Q_one_run"]) ==
         (988089, 329364, 5), "guarded source constants")
    need(r["has_subunit_boundary_pair"], "explicit limit of the delay obstruction")


def finite_period():
    r = short_period.run()
    expected = dict(period_max=8191, minimum_bound=4687852,
                    bound_attained_at=(7621, 12079), odd_starts_checked=2343925,
                    odd_steps=8174244, largest_odd_seen=439600764977,
                    longest_prefix=141, longest_start=1126015)
    need(r == expected, "complete finite-period induction domain and witness totals")


def choices():
    rs = relation_selection.main()
    expected = [(4, 1, {"subunit": 4}), (8, 1, {"subunit": 8}),
                (0, 0, {}), (0, 0, {}), (99, 41, {"base": 99})]
    for r, (n, d, f) in zip(rs, expected):
        need((r["relations"], r["distinct_carries"], r["outcomes"]) == (n, d, f),
             "complete relation choices on " + r["label"])
    need(len(rs) == len(expected), "five relation domains")
    need(rs[-1]["minimum"]["d"] == 1 and rs[-1]["minimum"]["h"] == -486,
         "ordinary minimum-carry base witness")


def means():
    r = mean_graph.main()
    expected = [(3326, 2271, 40, (24, 24)),
                (205384, 184299, 40, (24, 24)),
                (1321474, 959112, 306, (179, 179))]
    need(len(r["graphs"]) == len(expected), "three full mean domains")
    for g, (n, ex, length, rank) in zip(r["graphs"], expected):
        need((g["nodes"], g["immediate_exits"]) == (n, ex), "complete mean graph size")
        need(len(g["cycles"]) == 1 and g["cycles"][0]["source"] and
             g["cycles"][0]["length"] == length and
             tuple(g["cycles"][0]["rank"]) == rank, "only original recurrent cycle")
    need(r["graphs"][1]["tuples"] == 1086008 and
         r["graphs"][2]["tuples"] == 1321474, "exact multiset domains")


def switches():
    r = five_switch.main()
    need((r["one_phases"], r["five_identities"], r["integral_five_means"],
          r["distinct_five_means"], r["nonsource_five_means"]) ==
         (127, 8001, 1633, 1633, 1583), "entire five-term switch family")
    expected = [(48170, 23408), (83401, 39152), (121591, 56335), (194811, 92054)]
    need(len(r["graphs"]) == len(expected), "four denominator unions")
    for g, counts in zip(r["graphs"], expected):
        need((g["nodes"], g["immediate_exits"]) == counts, "complete weighted mean domain")
        need(len(g["cycles"]) == 1 and g["cycles"][0]["source"],
             "weighted means retain only source cycle")


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    jobs = [("exact constants, affine charges, literal mean and signed controls", finite_witnesses),
            ("entire short pair transport and actual fates", short_pairs),
            ("full large source and eleven-row raw-pair excursion", raw35_replay.main)]
    if not args.quick:
        jobs += [("exact short-period minimum and complete stopping induction", finite_period),
                 ("both complete canonical block catalogs and declared carry fates", catalog),
                 ("compressed guarded unbounded-delay first test", delay),
                 ("all four-phase relations on the five specified sources", choices),
                 ("all specified fixed-arity integer-mean graphs", means),
                 ("five-term identities and complete weighted two-point graphs", switches)]
    else:
        print("QUICK ONLY: stopping induction, catalogs, guarded delay and full graphs omitted")
    for name, job in jobs:
        job()
        checker.check(name, True)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
