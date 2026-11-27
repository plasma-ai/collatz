"""Replay labelled window identities, native controls and finite diagnostics.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/late_source_green/labelled_windows/evidence/main.py

Exact clauses: the band-shift identity on every residue through h=14;
finite two-window boundary inventories on the listed ordinary sources;
guarded coasting words (5,8,13), (41,65,60); affine-center original prices
at J=3,35,67,99,131; and coefficient multiplicativity at actual endpoints.
Diagnostics: Fourier laws at h=8,12,16,20; complete heads on source bands
4..22; all completed ancestry from original sources m<=2097151; cost
moments p=1,3/2,2; and moving families through J=129. Paths and guards
are integer-exact. Roots, moments, FFTs and reported numerical bounds are
floating diagnostics, never certified enclosures or infinite estimates.
Required inputs are explicit in the three local helper modules. Dependencies:
the repository environment (numpy and tools). Expected runtime: under two
minutes, single-threaded, under 4 GiB. All products go to ignored output/.
The analytic proofs carry the universal claims; no open norm is tested as
proved by this finite coverage. Failure is nonzero, including under -O.
"""

from contextlib import redirect_stdout
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))

import bands  # noqa: E402
import controls  # noqa: E402
import diagnostics  # noqa: E402


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    checker = Checker()
    checks = [
        ("labelled original prices, coasting and affine-center guards", controls.run),
        ("finite boundaries, Fourier diagnostics and incoming cost moments", diagnostics.run),
        ("complete finite late-head bands with overflow and horizon guards", bands.run),
    ]
    for i, (name, fn) in enumerate(checks):
        try:
            with (output / f"check_{i}.txt").open("w") as stream, redirect_stdout(stream):
                fn()
        except Exception as exc:
            checker.check(name, False, f"{type(exc).__name__}: {exc}")
            break
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
