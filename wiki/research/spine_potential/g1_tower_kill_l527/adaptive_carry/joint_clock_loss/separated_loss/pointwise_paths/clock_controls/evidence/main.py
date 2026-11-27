"""Replay finite ceiling cylinders, primitive exits, complete blocks and groups.

The default runs every declared finite domain, including the complete signed
matrix box. Finite sources may change between controls. No computation here
excludes an infinite path from one ordinary integer or proves a moving-target
theorem application. The guards remain active under Python optimization.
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
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path, help='write disposable profiles here')
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here / "util"))
    import paths
    import checks

    if args.outdir is not None:
        paths.OUT = args.outdir.resolve()
    paths.OUT.mkdir(parents=True, exist_ok=True)

    programs = [
        "ceiling_tests", "primitive_spacing", "prefix_lifts", "path_controls",
        "window_checks", "partition_prices", "primitive_repair", "signed_repair",
        "clock_laws", "smooth_control",
    ]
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
        print(f"    {time.monotonic()-started:.1f} seconds; output/{name}.txt", flush=True)
        if error:
            break
    verdict.check("all exact guards", checks.checker.passed)
    return verdict.finish()


if __name__ == "__main__":
    raise SystemExit(main())
