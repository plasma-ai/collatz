"""Replay modular contractions, literal boundary surgery and adaptive codes.

Run from the repository root with uv run --no-sync python -O and this path.
All calculations are exact. The full run writes no files and reads only
the retained mathematical inputs. Finite checks supplement written proofs;
they do not establish ordinary-source supplier nonemptiness.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "util"))
from tools import Checker, evidence_parser
import checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name in ("run_transfer", "sampling_failures", "boundary_identities",
                 "finite_selectors", "height_rigidity", "height_escape", "adaptive_windows",
                 "other_source_constructors"):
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
