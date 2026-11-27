"""Replay exact finite controls for L3780-L3785 and the joint-clock sketch.

Run from the repository root with uv run --no-sync python <this path>.
The default includes the full 1,933,312-word exploratory grid; --quick uses
its 256-word grid instead. Integer equalities, congruences, parity words and
inequalities are checked exactly. Floating logarithms are diagnostic only.
The programs use Python's standard library, SymPy and the shared Checker.
They do not prove the universal lemmas or the open growing-support supplier.
"""
from __future__ import annotations

import contextlib
import io
from pathlib import Path
import runpy
import sys
import time
import traceback

from tools import Checker, evidence_parser


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here / "util"))
    import checks

    output = here / "output"
    output.mkdir(exist_ok=True)
    verdict = Checker()
    programs = [
        "normalized_source", "potential", "grouping_charge", "toll_counter",
        "ternary_spike", "deep_spike", "pumped_word", "smooth_gauge",
        "fixed_cut", "controls", "moving_points", "positive_compression", "fractional_carry",
        "entropy", "lattice",
        "cut_inventory", "moving_centers", "center_search",
        "mixed_centers", "period_centers", "bank_cancel_centers",
    ]
    for name in programs:
        started = time.monotonic()
        before = checks.checks_performed
        captured = io.StringIO()
        path = here / "util" / f"{name}.py"
        old_argv = sys.argv
        sys.argv = [str(path)] + (["--quick"] if args.quick and name == "entropy" else [])
        error = ""
        try:
            with contextlib.redirect_stdout(captured):
                runpy.run_path(str(path), run_name="__main__")
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
            captured.write(traceback.format_exc())
        finally:
            sys.argv = old_argv
        (output / f"{name}.txt").write_text(captured.getvalue())
        nonempty = checks.checks_performed > before
        verdict.check(name, not error and nonempty, error or "no exact checks executed")
        print(f"    {time.monotonic()-started:.1f} seconds; fresh diagnostics in output/{name}.txt", flush=True)
    verdict.check("all exact guards", checks.checker.passed)
    return verdict.finish()


if __name__ == "__main__":
    raise SystemExit(main())
