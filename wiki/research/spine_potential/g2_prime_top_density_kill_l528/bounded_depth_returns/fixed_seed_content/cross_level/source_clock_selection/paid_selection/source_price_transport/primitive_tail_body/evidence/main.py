"""Exact evidence for L10272 and the primitive-tail-body research argument.

Checks complete primitive slices, original row embeddings, full-pd finite
renewal counterexamples, fixed-quality repairs, tail-price duals, formal
tail-capture controls, canonical sections and three native margin fixtures.
Also reconstructs exact cell dynamics, the fixed-bank paid-quality bound,
native price growth, actual departure waits, adaptive period rays and the
failed instantaneous source-bit rule. Downstream probes consume only data
regenerated earlier in this invocation; saved output is never a premise.
Arithmetic: Python integers and Fraction; floats in output are descriptive
only. Inputs are fixed in util/ and exact retained witnesses are in assets/.
No external mathematical theorem or network access is required.

Run from the repository root: uv run --no-sync python <this path>.
Full run only; expected runtime a few minutes, peak memory under 1 GiB.
Finite checks do not establish DIV, a cofinal acquisition rate, or L528.
The infinite arguments and their exact scope are on the owning pages.
"""

import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
sys.path.insert(0, str(ROOT))
from tools import Checker, evidence_parser

JOBS = (
    "arithmetic_controls", "paid_tail", "section_minima", "tail_margin",
    "zero_body", "tail_capture", "primitive_selection",
    "cell_dynamics", "periodic_acquisition", "departure_selection",
    "arithmetic_shadows", "cell_controls", "fixed_bank", "departure_debt",
    "shadow_debt", "source_credit",
)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    results = {}
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    for name in JOBS:
        run = subprocess.run(
            [sys.executable, "-O", str(HERE / "util" / (name + ".py"))],
            text=True, capture_output=True, check=False,
        )
        checker.check(name, run.returncode == 0, run.stderr[-4000:])
        if run.returncode:
            return checker.finish()
        try:
            results[name] = json.loads(run.stdout)
        except (ValueError, TypeError) as error:
            checker.check(name + " structured result", False, str(error))
            return checker.finish()
        (output / (name + ".json")).write_text(json.dumps(results[name], indent=2) + "\n")
    p = results["primitive_selection"]
    selected = [r for r in p["complete_all_anchor_fixtures"]
                if (r["p"], r["x"], r["cut"]) in
                ((3, 27, 23), (3, 27, 26), (3, 31, 11), (3, 31, 15))]
    reconstructed = {
        "primitive_bodies": selected,
        "quality_buffer_repairs": p["quality_buffer_repairs"],
        "monotonicity_small_box": p["monotonicity_small_box"],
        "native_tail_margin": results["tail_margin"],
        "section_minima": results["section_minima"],
    }
    retained = json.loads((HERE / "assets" / "witnesses.json").read_text())
    checker.check("reconstruct every retained witness", reconstructed == retained)
    checker.check("four complete counterexample bodies", len(selected) == 4)
    checker.check("complete bounded-core brute comparison", p["bounded_core_brute_slices"] == 1100)
    checker.check("complete pure brute comparison", p["brute_slice_checks"] == 64)
    checker.check("twenty actual first-return transitions", len(p["first_return_transitions"]) == 20)
    checker.check("twelve additional fixed-quality bodies", len(p["quality_buffer_repairs"]) == 6)
    minima = results["section_minima"]
    checker.check("section census through depth 22", [r["depth"] for r in minima] == list(range(1, 23)))
    checker.check("finite section lower comparison", all(r["above_2_to_depth"] for r in minima))
    fixtures = json.loads((HERE / "assets" / "acquisition_fixtures.json").read_text())
    rebuilt = {
        "shadows": [
            {k: r[k] for k in ("m", "P", "admissible_words", "shadow_union_upper_bound")}
            | {"word": r["witness"]} for r in results["arithmetic_shadows"]["shadow_entropy"]
        ],
        "periodic": [
            {k: r[k] for k in ("E_run", "J", "q", "j", "source_z", "cut", "Bq_strictly_greater_than", "cycle_entry")}
            for r in results["periodic_acquisition"]
        ],
        "departures": [
            {k: r[k] for k in ("J", "source_z", "source_bits", "departure", "first_pair_any_cut", "first_floor_loss")}
            | {"first_full_pd_pair_cut": r["first_full_pd_pair"]["t"], "wait": r["first_full_pd_pair"]["wait"]}
            for r in results["departure_debt"]
        ],
        "longer_periods": [
            {k: r[k] for k in ("m", "P", "source_z", "departure", "no_pair_through", "first_floor_loss", "cycle_entry", "eligible_prefix_lengths", "cheapest_tested_adaptive_pair_price_bits")}
            | {"full_pd_count": len(r["full_pd_depth_1_to_3_cuts_without_pair"])}
            for r in results["shadow_debt"]["shadow_debt"]
        ],
        "source_bits": [
            {k: r[k] for k in ("J", "source_bits", "first_any_pair", "zero_new_bits_without_a_pair", "direct_pairs_checked")}
            | {"full_pd_count": len(r["bounded_depth_full_pd_cuts_without_pair"])}
            for r in results["source_credit"]["source_bits"]
        ],
    }
    checker.check("reconstruct acquisition witnesses", rebuilt == fixtures)
    cells = results["cell_dynamics"]["local_and_transport"]
    checker.check("complete local criterion domain", cells["pairs"] == 28072)
    checker.check("all eligible primitive transitions", cells["transitions"] == 2346)
    checker.check("literal fixed-bank selected rows", len(results["fixed_bank"]["selected_checks"]) == 28)
    checker.check("fixed-bank primitive original domain", results["fixed_bank"]["small_originals_checked"] == 11400)
    checker.check("longer-period complete local domains", sum(r["complete_local_pairs_checked"] for r in results["shadow_debt"]["shadow_debt"]) == 237786)
    checker.check("source-bit independent original pullbacks", sum(r["direct_pairs_checked"] for r in results["source_credit"]["source_bits"]) == 370040)
    (output / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
