"""Exact evidence for L2349--L2353 and the primitive-sum repair controls.

Full and --quick both check all 206 deterministic changed-forcing sources,
474 scalar resolvents, 525 rational reset systems, nine complete seed unions,
the retained seed witnesses, the joint-residue shortening counterexample,
seven literal changed-map cycles, and all 11545611 edges of the H31 profile.
All arithmetic is integer or Fraction. The all-period conclusions use the
written proofs; no finite test proves a uniform seed bound or excludes E_min.
Inputs are local and deterministic; exhausted orbit caps fail. No Lean,
network, optimizer, or cached success is used. Runtime normally under a minute.
From the repository root: uv run --no-sync python -O <this path>.
"""

import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser


def main() -> int:
    evidence_parser(__doc__).parse_args()
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here / "util"))
    import packing, mean_seeds, residue_cut, repairs, h31

    checker = Checker()
    result = packing.main()
    expected = {
        "ordinary_changed_forcing_sources": 206,
        "cuts": 1078,
        "differing_column_groups": 51,
        "q_window_groups": 2219,
        "variable_column_groups": 684,
        "variable_q_window_groups": 1525,
        "absolute_order_exchanges": 35,
        "exact_mean_valuations": 51,
        "coupled_mean_cylinders": 20,
        "exceptional_normal_prefix_tests": 5741,
        "balanced_group_transitions": 4,
        "scalar_resolvent_tests": 474,
        "reset_envelope_tests": 525,
    }
    for key, count in expected.items():
        checker.check(key, result[key] == count)
    checker.check("forcing-25 control remains in its changed-forcing domain",
                  result["forcing_25_control"]["f"] == 25)
    seeds = mean_seeds.main()["rows"]
    retained = json.loads((here / "assets" / "seed_witnesses.json").read_text())
    checker.check("fresh complete seed closures match the declared witness data", seeds == retained)
    for row in retained:
        witness = row["witness"]
        numerator = row["d"] - 3 * witness["seed"]
        mean_seeds.need(witness["seed"] > 0 and witness["seed"] % 2 == 1 and numerator > 0,
                        "retained witness begins at an allowed crossing seed")
        value = numerator >> mean_seeds.v2(numerator)
        for vertex in witness["path"]:
            mean_seeds.need(value == vertex, "retained path replay")
            numerator = 3 * value + row["d"]
            valuation = mean_seeds.v2(numerator)
            value = numerator >> valuation
        checker.check("terminal witness at d=" + str(row["d"]),
                      valuation == row["Gamma"] == witness["valuation"]
                      and value == witness["odd_output"])
    shortened = residue_cut.main()
    checker.check("full arc sum fails while its difference conductor passes",
                  shortened["arc"]["sum_increment_residue"] == 763
                  and shortened["arc"]["difference_increment_residue"] == 0)
    repair = repairs.main()
    checker.check("reversal exchange and companion failures with all named controls",
                  repair["exchange"]["qMf"] == 5
                  and repair["companion"]["actual_exponents"] == [10, 1]
                  and len(repair["literal_controls"]) == 7)
    profile = h31.main()
    checker.check("complete H31 phase classification",
                  profile["phases_with_S_below_Bplus1"] == 3264955
                  and profile["phases_with_S_above_Bplus1"] == 8280656
                  and profile["peak_at"] == 1296977)
    print("Complete source transports, finite seed closures, and exact failures replayed. "
          "Uniform seed suppliers and the constant-height target remain open.")
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
