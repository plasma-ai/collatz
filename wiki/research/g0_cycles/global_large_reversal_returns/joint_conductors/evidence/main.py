"""Exact author evidence for L2073--L2077 and the open L2078 proposal.

Run from the repository root:
uv run --no-sync python wiki/research/g0_cycles/global_large_reversal_returns/joint_conductors/evidence/main.py

Full default, no quick subset. Integer and Fraction arithmetic; deterministic
seeds. Checks normalization, the complete-return correction, 4088 repeated-base
instances, projective-period examples, and all named controls. Also regenerates
three near-cycle words of length 190537. Expected runtime a few minutes,
memory below 1 GiB. Finite tests corroborate author proofs; they establish no
uniform source exclusion and give no independent verification tier.
All obligation checks remain active under Python -O.
"""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    summary = Checker()
    for module, label in [
        (
            "arithmetic",
            "normalizations, complete returns, repeated bases and literal controls",
        ),
        (
            "period",
            "projective periods, graph counterexamples and changing primitive words",
        ),
    ]:
        try:
            with redirect_stdout(StringIO()):
                runpy.run_path(str(HERE / "util" / f"{module}.py"), run_name="__main__")
            summary.check(label, True)
        except Exception as exc:
            summary.check(label, False, repr(exc))
    try:
        import graph

        with redirect_stdout(StringIO()):
            graph.calibration()
            graph.crosscheck()
        summary.check(
            "full graph and seed-only reduction agree on finite controls", True
        )
    except Exception as exc:
        summary.check(
            "full graph and seed-only reduction agree on finite controls",
            False,
            repr(exc),
        )
    try:
        import word

        with redirect_stdout(StringIO()):
            word.near()
        summary.check(
            "three exact near-cycle words defeat the real-floor shortcut", True
        )
    except Exception as exc:
        summary.check(
            "three exact near-cycle words defeat the real-floor shortcut",
            False,
            repr(exc),
        )
    return summary.finish()


if __name__ == "__main__":
    raise SystemExit(main())
