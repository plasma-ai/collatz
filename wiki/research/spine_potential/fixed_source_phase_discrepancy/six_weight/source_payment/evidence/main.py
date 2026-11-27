"""Exact evidence for source prices, rate constructions and bounded scale sectors.

Run from the repository root:
  uv run --no-sync python -O wiki/research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/main.py

Default and --quick both run the full declared domain. All certificate
comparisons use integers or Fractions. Dependencies are the standard library,
the repository tools harness, and NumPy imported by the existing original-source
window evaluator. No optimizer or external input is needed. Expected runtime is
under two minutes on a contemporary workstation; the measured runtime is printed.

Coverage: all 32768 fixed original sources through the certified cycle bases;
3539 source-price windows at N=11..202 and j<=32; complete windows at n=1..10;
eight infinite-tail bases and the analytic band 33<=j<=64; rate-construction
checks, longer fixed-source price tests, signed-map controls, original I_16
windows, and two scoped formal relaxation failures. The analytic proofs, rather
than finite sampling, supply the infinite-horizon conclusions. The full S6
conjecture and L529 remain open.
"""

import json
from fractions import Fraction as F
from pathlib import Path
import sys
import time

from tools import Checker, evidence_parser
from util import model, original_sources, relaxations, sectors


OUTPUT = Path(__file__).resolve().parent / "output"
checker = Checker(quiet=True)


def need(ok, label):
    if not checker.check(label, bool(ok)):
        raise ValueError(label)


def run():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    model.exact_local_identity()
    rate_count = model.rate_window_checks()
    need(rate_count == 11007, "integer rate-window construction on its full grid")
    controls = model.controls()
    prices = model.local_price_tests()
    need(all(row["passes"] for row in prices), "fixed-source price first tests with certified tails")
    result = sectors.run()
    need(result["cycle_entry_horizon"] == 193 and result["last_sources"] == [26623],
         "exact cycle entrance domain")
    need(result["M"] == 32768 and result["tested_child_horizons"] == [11, 202],
         "unchanged original head and complete finite horizon coverage")
    need(result["finite_windows"] == 3539, "all declared finite source-price windows")
    need(F(result["worst"]["upper"]) == F(6702840603371, 15305500800000),
         "worst finite source-price comparison")
    need(max(F(row["envelope"]) for row in result["infinite_tail_bases"]) ==
         F(648205975088061659, 3979330554973200442195968),
         "eight exact bases for the infinite-horizon contraction")
    need(result["square_budget"] == 32363514, "certified all-horizon coefficient moment")
    need(F(result["band_upper"]) == F(1688850264807861, 3518437208883200),
         "same-head analytic extension through scale 64")
    need(max(F(row["ratio"]) for row in result["short_horizon_bases"]) == F(47, 162),
         "complete positive-source short-horizon bases")
    failures = relaxations.run()
    need(F(failures["coprime_scalar_atom"]["child"][-1]) > F(1, 2),
         "coprime scalar propagation counterexample")
    need(len(failures["frozen_head_countermodels"]) == 5,
         "fixed source labels in the frozen-head countermodel tests")
    originals = original_sources.run()
    need(len(originals) == 2, "original I_16 windows at 22 and 55 with terminal cuts")
    output = dict(sector=result, controls=controls, first_prices=prices,
                  rate_checks=rate_count, relaxations=failures,
                  original_source_windows=originals)
    (OUTPUT / "checks.json").write_text(json.dumps(output, indent=2) + "\n")
    print("All finite obligations and the exact infinite-tail bases passed.", flush=True)


def main():
    evidence_parser(__doc__).parse_args()
    started = time.monotonic()
    print("FULL DECLARED COVERAGE; no all-scale conclusion", flush=True)
    try:
        run()
    except Exception as error:
        checker.check("completed declared evidence", False, str(error))
        print(f"Evidence failed: {error}", flush=True)
    print(f"Elapsed seconds: {time.monotonic() - started:.2f}", flush=True)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
