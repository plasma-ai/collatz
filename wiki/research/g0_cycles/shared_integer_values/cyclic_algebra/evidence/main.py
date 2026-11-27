"""Exact cyclic-algebra, grouped-descent and signed-difference evidence.

Default: all finite scopes in the owning research pages, including the full
(20,33) and (22,35) capped cells (about 15 minutes). --quick omits those two
cells and the large selector/calibration censuses; it still checks every
retained counterexample, the one-interval finite reduction, grouped rows,
and all signed-return graphs through separation 20. Arithmetic uses Python
integers/Fraction and python-flint resultants; no floating comparison is used.
This checks author evidence, not the open uniform suppliers.
"""

import json
from pathlib import Path
import subprocess
import sys
from time import perf_counter

from tools import Checker, evidence_parser


OWNER = Path(__file__).resolve().parent


def probe(checker, name, *arguments):
    print("CHECK:", name, *arguments, flush=True)
    result = subprocess.run(
        [sys.executable, "-O", str(OWNER / "util" / (name + ".py")),
         *map(str, arguments)], capture_output=True, text=True,
    )
    if not checker.check(name + " execution", result.returncode == 0,
                         result.stderr[-4000:]):
        raise RuntimeError(name + " failed")
    rows = [json.loads(line) for line in result.stdout.splitlines() if line]
    output = OWNER / "output"
    output.mkdir(exist_ok=True)
    (output / (name + ".jsonl")).write_text(result.stdout)
    return rows


def main():
    start = perf_counter()
    args = evidence_parser(__doc__).parse_args()
    c = Checker()
    if args.quick:
        print("REDUCED COVERAGE: large norm-cell, height-one, and offset-orbit "
              "censuses omitted; signed-return coverage remains t=1,...,20.", flush=True)

    witness = json.loads((OWNER / "assets/negative_anchor_counterexample.json").read_text())
    rows = witness["edges"]
    B = 2**witness["t"] - 1
    c.check("rank counterexample domain and connected path",
            witness["t"] == 14 and witness["anchor"] == 5
            and len(rows) == 164 and rows[0][0] == -5 and rows[-1][1] == -21
            and all(a[1] == b[0] for a, b in zip(rows, rows[1:])))
    c.check("every counterexample edge is literal with exact exponent",
            all(x % 2 and y % 2 and b >= 1 and 3*x+B == (-1)**s*2**b*y
                and (not s or b >= witness["t"]+1) for x, y, s, b in rows)
            and [s for x, y, s, b in rows] == [0]*163+[1]
            and sum(b for x, y, s, b in rows) == 302
            and max(abs(x) for edge in rows for x in edge[:2]) == 5298027)

    native = probe(c, "native_checks")
    controls = [r for r in native if "all_rotations_checked" in r]
    c.check("nine native controls at every rotation retain full forcing",
            len(controls) == 9 and all(r["integral"] and r["identity"]
                                     and r["full_forcing_divides"] for r in controls))
    transient = next(r["transient"] for r in native if "transient" in r)
    c.check("27 transient has an actual nonzero closure boundary",
            (transient["source"], transient["end"], transient["E"],
             transient["boundary"]) == (27, 593, 21, -1186988032))
    structural = probe(c, "structural_checks")
    projection = structural[0]["projection"]
    c.check("nonfaithful field projection counterexample",
            projection["D"] == 295 and abs(projection["norm_beta"]) == 25
            and projection["lambda_coordinates"] == ["19/4", "0", "31/8", "0", "49/16", "0"])
    c.check("all reconstructed interval profiles obey the admissibility criterion",
            structural[-1]["interval_profiles"] == 17842
            and structural[-1]["bad_admissible"] == [])
    interval = probe(c, "one_interval_bound")[0]
    c.check("complete finite leg of the conditional interval exclusion",
            interval["finite_K_with_coarse_bound"] == 504
            and interval["finite_K_no_16_over_5_cell"] == 3
            and [r["norm"] for r in interval["coprime_residual_profiles"]] == [9, 3, 35, 37])

    target = probe(c, "target_cells", "8,13", "11,18", "13,21", "14,23")
    c.check("complete minimum-five additive candidate comparisons",
            [[r["counts"][k] for k in ["words", "eligible", "canonical", "alpha_added", "union_fail"]]
             for r in target] == [[99,79,30,0,49], [1768,256,151,1,104],
                                  [9690,7753,817,3,6933], [35530,335,243,0,92]])
    c.check("dual and changed-degree candidates add no certificates in these cells",
            all(r["counts"]["dual_added"] == r["counts"]["degree_added"] == 0 for r in target))
    comparison = probe(c, "member_tests", "--cells", "11,19", "13,22", "14,23")
    c.check("unfiltered additive comparison cells retain their separate scope",
            [[r["counts"][k] for k in ["words", "raw_pass", "new_pass"]] for r in comparison]
            == [[3978,519,7], [22610,1694,16], [35530,1777,4]])
    selector = probe(c, "norm_divisibility_branch", "8,13")
    branch = selector[0]["branches"]
    c.check("matched-root unit factor supplies a strict additive certificate",
            len(branch) == 1 and branch[0]["norm"] == 1631
            and branch[0]["best"]["norm"] == 233
            and branch[0]["best"]["divisors"] == [[3,-1]])
    units = probe(c, "unit_repair")[0]
    c.check("unrestricted selector failure and the bounded unit repair",
            units["states"] == 539 and len(units["words"]) == 1
            and units["words"][0]["best"]["states"] == 1
            and units["words"][0]["minimum"] == "12837524597/5103150191"
            and units["norm"] == 1600914349568801)

    folded = probe(c, "folded_shared_values", "6,10", "9,15", "10,16", "12,20", "15,24")
    cells = [r for r in folded if "primitive_capped" in r]
    c.check("five complete grouped-forcing censuses",
            [[r[k] for k in ["primitive_capped", "constant_odd", "pure_two", "descent_supplier"]]
             for r in cells] == [[21,4,0,3], [375,27,4,19], [518,23,0,23],
                                 [7206,169,17,133], [58033,247,31,237]])
    paired = probe(c, "pair_fold_check")
    control = paired[1]["offset_59_pair_control"]
    c.check("27 paired identities and the forcing-sensitive native cycle",
            paired[0]["pair_identities"] == 27 and control["delta"] == ["-57", "3", "93"]
            and control["signs"] == [1,1,-1] and control["t"] == 2
            and control["c"] == 59)
    c.check("primitive three-sheet dyadic descent is nonempty",
            paired[2]["pure_two_primitive"]["fold"]["fold_values"]
            == ["211/13", "323/13", "491/13", "743/13", "1121/13"])

    signed = probe(c, "difference_graph", *range(1, 19))
    c.check("closed graphs through t=18 have no odd-reflection walk",
            len(signed) == 18 and all(r["closed"] and not r["cuts"]
                                     and r["witness"] is None for r in signed))
    returns = probe(c, "return_monotonicity", "--saturated", *range(1, 21))
    c.check("all saturated negative-anchor returns through t=20 decrease",
            len(returns) == 20 and all(r["saturated"] and not r["bad"] for r in returns)
            and [r["vertices"] for r in returns[-2:]] == [469889,525575])

    if not args.quick:
        selector = probe(c, "norm_divisibility_branch", "17,27", "18,29")
        c.check("two complete larger minimum-five selector cells",
                [(r["words"],r["eligible"],r["branches"]) for r in selector]
                == [(312455,312455,[]), (1193010,882205,[])])
        profiles = probe(c, "profile_selector", "8,13", "14,23", "20,33", "21,34", "22,35", "26,43", "27,44")
        c.check("complete height-one successor profiles",
                [r["profiles"] for r in profiles] == [36,1296,46656,69984,104976,1679616,2519424]
                and [r["eligible_norm_branches"] for r in profiles] == [1,0,0,0,0,0,0])
        offset = probe(c, "offset_selector", "--qmax", "3001", "--seedmax", "30000")[-1]["summary"]
        c.check("actual offset-cycle bounded calibration",
                [offset[k] for k in ["cycles", "eligible", "truncated_paths", "coprime_branches", "full_branches"]]
                == [4378,230,0,1,0])
        full = probe(c, "full_selector", "20,33", "22,35")
        full = [r for r in full if "words" in r]
        c.check("full capped cells and the single below-five survivor",
                [r["words"] for r in full] == [17368680,42181080]
                and all(not r["branches"] for r in full)
                and len(full[0]["below_five"]) == 1 and not full[1]["below_five"]
                and full[0]["below_five"][0]["minimum_numerator"] == 12837524597)

    print(f"Elapsed: {perf_counter()-start:.1f} seconds.")
    return c.finish()


if __name__ == "__main__":
    raise SystemExit(main())
