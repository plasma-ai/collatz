"""Replay finite controls for paid separation and the separated loss supplier.

Default: forced and random separation controls, terminating integer fixtures,
fixed-source prefixes, source-one and cycle controls, all finite certificate
edges, structured adversaries, and the declared exhaustive partition classes.
--quick omits the structured searches and partition enumeration. No run proves
the universal lemmas or the unbounded-bank cycle estimate. All guards remain
active under Python optimization; floating logarithms are diagnostics only.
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
    programs = [(name, []) for name in (
        "separated", "terminating", "eventual_separation",
        "source_and_potential", "finite_certificate",
    )]
    if not args.quick:
        programs += [("structured", ["floor"]), ("structured", ["greedy"]),
                     ("partitions", [])]
    for name, extra in programs:
        label = "_".join([name] + extra)
        started = time.monotonic()
        before = checks.checks_performed
        captured = io.StringIO()
        path = here / "util" / f"{name}.py"
        old_argv = sys.argv
        sys.argv = [str(path)] + extra
        error = ""
        try:
            with contextlib.redirect_stdout(captured):
                runpy.run_path(str(path), run_name="__main__")
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
            captured.write(traceback.format_exc())
        finally:
            sys.argv = old_argv
        (output / f"{label}.txt").write_text(captured.getvalue())
        nonempty = checks.checks_performed > before
        verdict.check(label, not error and nonempty, error or "no exact checks executed")
        print(f"    {time.monotonic()-started:.1f} seconds; fresh diagnostics in output/{label}.txt",
              flush=True)
    verdict.check("all exact guards", checks.checker.passed)
    print(f"    {checks.checks_performed} exact guards executed", flush=True)
    return verdict.finish()


if __name__ == "__main__":
    raise SystemExit(main())
