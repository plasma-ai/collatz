"""Exact cyclic carry, cell, root, and normalization evidence.

Run from the repository root with uv run --no-sync python -O followed by
this file's repository-relative path. Uses integer and Fraction arithmetic,
the enclosing source model, L2113 source words, and nine explicit overhang
words. Checks the full 484-cell size-preserving exclusion at forcing 251,
all nine retained literal strips, 107 target carries, 17 affine-root controls,
the widened local cylinder, positive/signed correction controls, half-cut
congruences, finite legal residue images and context widths. No
universal ordinary-unit selection theorem is asserted. --quick is full scope.
"""
from pathlib import Path
import contextlib
import sys

from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
from paths import OUT
import cycle_cells
import literal_composition
import overhang
import shorter_cells
import controls
import affine_roots
import normalization
import simultaneous
import cut_coupling


def main():
    evidence_parser(__doc__).parse_args()
    OUT.mkdir(parents=True,exist_ok=True)
    checker=Checker()
    modules=(cycle_cells,literal_composition,overhang,shorter_cells,controls,
             affine_roots,normalization,simultaneous,cut_coupling)
    # Dependent output is regenerated in order in this invocation. No PASS
    # file, saved count, or previous output controls the exit status.
    with (OUT/'checks.txt').open('w') as log:
        for module in modules:
            try:
                with contextlib.redirect_stdout(log):
                    module.main()
            except Exception as exc:
                checker.check(module.__name__,False,str(exc))
                return checker.finish()
            checker.check(module.__name__,True)
    return checker.finish()


if __name__=='__main__':
    sys.exit(main())
