"""Replay finite-horizon integer families, cycle witnesses and packet trees.

Default: all polynomial controls, complete-word cut partitions, four exact
cycle certificates, weighted tree dynamic programming, adaptive rotations and
primewise matching controls. --quick omits both large tree programs. These
checks do not prove the asymptotic profiles, a global optimum for large trees,
the cofinal H1 tree estimate, or the uniform cycle-loss conjecture.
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
    programs = ["finite_horizon", "cross_profiles", "first_tests", "tree_controls"]
    if not args.quick:
        programs += ["weighted_trees", "adaptive_trees"]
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
