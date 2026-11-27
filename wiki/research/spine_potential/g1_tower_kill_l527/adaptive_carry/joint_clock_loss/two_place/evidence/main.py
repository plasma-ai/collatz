"""Replay finite drift, prefix forms, full products and primitive predictor prices.

The default runs every stated finite domain. Exact integer and rational guards
remain active under optimization; printed logarithms are diagnostics. No finite
check proves Evertse's unspecified constant or an infinite integer exclusion.
"""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path
import runpy
import sys
import time
import traceback

from tools import Checker, evidence_parser


def main() -> int:
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--outdir", type=Path, help="write disposable profiles here")
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here / "util"))
    import paths
    import checks

    if args.outdir is not None:
        paths.OUT = args.outdir.resolve()
    paths.OUT.mkdir(parents=True, exist_ok=True)
    programs = ["two_place_tests", "rational_models", "integer_models", "prefix_forms",
                "reciprocal_products", "curvature_tests", "center_charge"]
    verdict = Checker()
    for name in programs:
        started = time.monotonic()
        before = checks.checks_performed
        captured = io.StringIO()
        error = ""
        print(f"running {name}", flush=True)
        try:
            with contextlib.redirect_stdout(captured):
                runpy.run_path(str(here / "util" / f"{name}.py"), run_name="__main__")
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
            captured.write(traceback.format_exc())
        (paths.OUT / f"{name}.txt").write_text(captured.getvalue())
        verdict.check(name, not error and checks.checks_performed > before,
                      error or "no exact guards executed")
        print(f"    {time.monotonic()-started:.1f} seconds", flush=True)
        if error:
            return verdict.finish()

    def result(name):
        return json.loads((paths.OUT / name).read_text())

    models = result("integer_model_results.json")
    verdict.check("strict-floor countercontrols", [(r["p"], r["floor_violations"]) for r in models]
                  == [(0, 3006), (2, 3057)])
    products = result("reciprocal_product_results.json")
    scan = products["source_one"]["extrapolation"]
    verdict.check("complete signed-center domain", scan["pairs"] == 256*255//2)
    verdict.check("exact small-height scan", scan["low_height_pairs"] == 2184
                  and scan["positive_surplus_count"] == 545
                  and scan["all_low_height_nonpositive"])
    curvature = result("curvature_results.json")
    verdict.check("complete family curvature domains", all(r["exact_curvature_checks"] == 32*31//2
                  for r in curvature["monotone_families"]))
    charges = result("center_charge_results.json")
    verdict.check("joint-content domain", charges["combined_debt"]["exact_cases"] == 36805)
    verdict.check("all exact guards", checks.checker.passed)
    return verdict.finish()


if __name__ == "__main__":
    raise SystemExit(main())
