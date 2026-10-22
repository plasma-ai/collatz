#!/usr/bin/env python3
"""Rerun the canonical ideal-relation evidence for L725.

Run from the claim directory with uv run --no-sync python evidence/main.py.
The canonical
battery documents its finite domains and checks the literal decorated words,
their original gcds, and the formulas used by the universal proof. This
dispatcher adds no mathematical checks and preserves the battery's status.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> int:
    """Run the canonical evidence without changing its exit status."""
    corpus_root = Path(__file__).resolve().parents[4]
    target = (
        corpus_root
        / 'research/spine_potential/no_nontrivial_t_cycles_l526'
        / 'routes/order_carrier_omission_path/ideal_relation/evidence/main.py'
    )
    return subprocess.run(  # noqa: S603 -- Fixed repository path; no external input.
        [sys.executable, str(target)],
        cwd=corpus_root.parent,
        check=False,
    ).returncode


if __name__ == '__main__':
    raise SystemExit(main())
