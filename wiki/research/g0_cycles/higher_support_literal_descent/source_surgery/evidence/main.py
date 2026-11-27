"""Replay all-prime transport, affine certificates and atomic parity surgery.

Run from the repository root with uv run --no-sync python -O and this path.
Exact integer/Fraction arithmetic, deterministic, no writes; full run takes
minutes. Assets fix the declared cells and witnesses, not a success cache.
Universal results have separate written proofs; no independent tier is claimed.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "util"))
from tools import Checker, evidence_parser
import checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name in ("algebra", "selection_cells", "affine_certificates", "two_block_obstruction",
                 "local_obstructions", "source_paths", "complement_holonomy", "shadow_support",
                 "adaptive_support"):
        print("Checking " + name + " ...", flush=True)
        try:
            detail = getattr(checks, name)()
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(detail, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
