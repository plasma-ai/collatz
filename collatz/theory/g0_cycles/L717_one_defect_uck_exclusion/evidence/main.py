#!/usr/bin/env python3
"""Rerun the canonical one-defect UCK evidence battery.

Run from the claim directory with python3 evidence/main.py after installing
the repository's shared tools package. No arguments are needed. Runtime
and checked domains are documented by the canonical route evidence index.
This dispatcher adds no mathematical checks: the battery's finite
identities, constants, controls, and censuses do not prove the universal
closure or reverify Hercher's published computation.
"""

import subprocess
import sys
from pathlib import Path


def main() -> int:
    # Filed at collatz/theory/g0_cycles/L717_one_defect_uck_exclusion/evidence/.
    corpus_root = Path(__file__).resolve().parents[4]
    target = (
        corpus_root
        / "research/spine_potential/no_nontrivial_t_cycles_l526"
        / "routes/one_defect_uck_rung/evidence/main.py"
    )
    return subprocess.run(
        [sys.executable, str(target)],
        cwd=corpus_root.parent,
        check=False,
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
