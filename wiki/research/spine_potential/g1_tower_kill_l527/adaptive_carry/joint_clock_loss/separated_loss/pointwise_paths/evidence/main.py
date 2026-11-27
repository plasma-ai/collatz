"""Replay pointwise-path, polynomial-tree, complete-word and pd controls.
Default checks every retained exact input and every declared finite tree.
--quick omits the 16/32-edge floor-tree optimization program only.
No finite check proves an infinite path exclusion or its contrary.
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
    import paths
    import checks

    verdict = Checker()
    programs = ["path_replay", "exact_controls", "tree_polynomials", "word_clock"]
    if not args.quick:
        programs += ["floor_trees"]
    for name in programs:
        started = time.monotonic()
        before = checks.checks_performed
        captured = io.StringIO()
        error = ""
        try:
            with contextlib.redirect_stdout(captured):
                runpy.run_path(str(here / "util" / f"{name}.py"), run_name="__main__")
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
            captured.write(traceback.format_exc())
        (paths.HERE / f"{name}.txt").write_text(captured.getvalue())
        verdict.check(name, not error and checks.checks_performed > before,
                      error or "no exact guards executed")
        print(f"    {time.monotonic()-started:.1f} seconds; fresh output/{name}.txt", flush=True)
        if error:
            break
    verdict.check("all exact guards", checks.checker.passed)
    print(f"    {checks.checks_performed} exact guards executed", flush=True)
    return verdict.finish()


if __name__ == "__main__":
    raise SystemExit(main())
