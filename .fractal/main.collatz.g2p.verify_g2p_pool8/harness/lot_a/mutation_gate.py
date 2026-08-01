#!/usr/bin/env python3
"""Mutation audit of L583's claimed entering-point evidence gate.

The pinned intercept_uniform.py computes b_max but only gates a much weaker
inequality.  This script makes every printed b_max one too small; success of
the mutant demonstrates that 67/490/24737 are not exit-determining there.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path


REL = Path("math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/intercept_uniform.py")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("frozen_archive_root")
    parser.add_argument("--timeout", type=int, required=True)
    args = parser.parse_args()
    source = Path(args.frozen_archive_root).resolve() / REL
    text = source.read_text()
    needle = "    fires = D * (3 * (1 << b_max) + occ_bound + 1) + c_ub < (1 << N)\n"
    replacement = "    b_max -= 1  # verifier mutation: falsify every filed exact point\n" + needle
    assert text.count(needle) == 1, "pinned source shape changed"
    mutant = text.replace(needle, replacement)
    with tempfile.TemporaryDirectory(prefix="l583_mutant_") as td:
        path = Path(td) / "intercept_uniform_mutant.py"
        path.write_text(mutant)
        proc = subprocess.run(
            [sys.executable, str(path)], text=True, capture_output=True,
            timeout=args.timeout,
        )
    expected_mutants = ["ceiling b=66", "ceiling b=489", "ceiling b=24736"]
    seen = [s for s in expected_mutants if s in proc.stdout]
    print(proc.stdout)
    print(f"mutant return code: {proc.returncode}")
    print(f"mutated filed points observed: {seen}")
    if proc.returncode == 0 and len(seen) == len(expected_mutants) and "ALL PASS" in proc.stdout:
        print("FINDING: falsifying 67/490/24737 by one still yields ALL PASS")
        return 0
    print(proc.stderr)
    print("mutation audit did not reproduce the expected gate defect", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
