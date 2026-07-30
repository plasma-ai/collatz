#!/usr/bin/env python3
"""Mutation control for CONVERGE's own two checkers.

Plants content mutations on scratch copies of `independent_check.py` and
`new_work.py` and requires each to exit nonzero at a NAMED check — the same
discipline `wiki/approach_vetting.md` ruling (iv) puts on committed evidence.
No original file is touched: every mutant is written under --output-dir.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

MUTATIONS = [
    # (source, description, old, new, check name that must fail)
    ("independent_check.py", "shift the (RB) bracket's upper constant 2 -> 1",
     "rb_ok = all((i + 2) ** c * den[i] <= (1 << c) * num[i] < 2 * (i + 2) ** c * den[i]",
     "rb_ok = all((i + 2) ** c * den[i] <= (1 << c) * num[i] < 1 * (i + 2) ** c * den[i]",
     "C1_RB_bracket"),
    ("independent_check.py", "corrupt the (FT) series by dropping the 3-power shift",
     "        total += (1 << e) * pow(pow(3, p + 1, mod), -1, mod)",
     "        total += (1 << e) * pow(pow(3, p + 2, mod), -1, mod)",
     "A_FT_identity"),
    # NB: the mutation must STRENGTHEN the asserted inequality into a false
    # one. 1/R_i lies in (1/(i+2), 2/(i+2)], so claiming 1/R_i >= 4/(i+2) is
    # false at every i; claiming a weaker bound would survive vacuously.
    ("independent_check.py", "inflate the c=1 harmonic comparison constant to 4",
     "      all(2 * (i + 2) * dn1[i] >= n1[i] for i in range(NB)),",
     "      all((i + 2) * dn1[i] >= 4 * n1[i] for i in range(NB)),",
     "D_c1_lower_bound_is_harmonic"),
    ("new_work.py", "break the cylinder identity by dropping the seed term",
     "        if xs[N] != P * (n + S):                       # L601's cylinder identity",
     "        if xs[N] != P * S:                             # L601's cylinder identity",
     "N2_cylinder_identity"),
    ("new_work.py", "inflate the Abel-Dini constant 3 -> 4",
     "        if inv_x != 3 * b / (n + Bprev):",
     "        if inv_x != 4 * b / (n + Bprev):",
     "N2e_abel_dini"),
    ("new_work.py", "claim the critical words' ratio grows linearly in D_i",
     "    if not lg <= c * (NB + 2).bit_length():",
     "    if not lg >= D[NB] // 3:",
     "N4_critical_polynomial"),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output-dir", type=Path,
                    # mutant scratch copies never default into the tracked tree
                    default=Path(tempfile.mkdtemp(prefix="mutation_scratch_")))
    args = ap.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    here = Path(__file__).resolve().parent

    failures = []
    for idx, (src, desc, old, new, want_check) in enumerate(MUTATIONS):
        text = (here / src).read_text()
        if text.count(old) != 1:
            print(f"FAIL mutation_{idx}: anchor not unique in {src} ({text.count(old)} hits)")
            failures.append(idx)
            continue
        mutant = args.output_dir / f"mutant_{idx}_{src}"
        mutant.write_text(text.replace(old, new))
        proc = subprocess.run([sys.executable, str(mutant)],
                              capture_output=True, text=True)
        (args.output_dir / f"mutant_{idx}.log").write_text(proc.stdout + proc.stderr)
        caught = f"FAIL {want_check}" in proc.stdout
        died = proc.returncode != 0
        if died and caught:
            print(f"PASS mutation_{idx} ({src}: {desc}): rc={proc.returncode}, "
                  f"caught at FAIL {want_check}")
        elif died:
            print(f"PASS mutation_{idx} ({src}: {desc}): rc={proc.returncode}, "
                  f"died but not at {want_check} — see mutant_{idx}.log")
        else:
            print(f"FAIL mutation_{idx} ({src}: {desc}): SURVIVED (rc=0)")
            failures.append(idx)

    print()
    if failures:
        print(f"MUTATIONS SURVIVED: {failures}")
        return 1
    print("VERDICT ALL MUTATIONS CAUGHT")
    return 0


if __name__ == "__main__":
    sys.exit(main())
