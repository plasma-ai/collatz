#!/usr/bin/env python3
"""Run and validate the verifier-authored #print axioms probe.

Only Python's standard library is used.  The caller supplies the extracted,
built Lean project explicitly; no working-tree Lean source is inferred.
"""

from __future__ import annotations

import argparse
import os
import pathlib
import re
import subprocess
import sys


DECLS = (
    "Collatz.l393_syracuse_transfer",
    "Collatz.l393Ratio_pos",
    "Collatz.l393Y_eq_x0_mul_product_syracuse",
    "Collatz.l393_ratioDrifts_iff_not_cofinallyTame",
    "Collatz.l393_four_cell_classification",
    "Collatz.l393_cells_pairwise_disjoint",
    "Collatz.l393_exact_factorization",
    "Collatz.l393_exact_factorization_syracuse",
    "Collatz.l393_killDIV_iff_wholeTameSideEmpty_of_fakeDIV",
    "Collatz.l393_l325c_lower_constant",
    "Collatz.l393Product_bounded_of_reciprocalConvergent",
    "Collatz.l393_fakeDIV_empty",
    "Collatz.l393_fakeDIV_empty_syracuse",
    "Collatz.l393_killDIV_iff_wholeTameSideEmpty",
    "Collatz.l393_killDIV_iff_wholeTameSideEmpty_syracuse",
    "Collatz.l393_quantified_dip_cost",
    "Collatz.l393_quantified_dip_cost_syracuse",
)
ALLOWED = ("propext", "Classical.choice", "Quot.sound")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lean-root", type=pathlib.Path, required=True)
    parser.add_argument("--probe", type=pathlib.Path, required=True)
    parser.add_argument(
        "--inject-fourth-axiom",
        action="store_true",
        help="mutation-audit input: force the validator to reject decoration",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    lean_root = args.lean_root.resolve()
    probe = args.probe.resolve()
    probe_from_lean_root = os.path.relpath(probe, lean_root)
    command = ["lake", "env", "lean", probe_from_lean_root]
    run = subprocess.run(
        command,
        cwd=lean_root,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    print("COMMAND=" + " ".join(command))
    print(run.stdout, end="" if run.stdout.endswith("\n") else "\n")
    if run.returncode != 0:
        print(f"PROBE_PROCESS=FAIL returncode={run.returncode}")
        return 1

    # Lean currently prints: 'name' depends on axioms: [a, b, c]
    found: dict[str, tuple[str, ...]] = {}
    pattern = re.compile(r"'([^']+)' depends on axioms: \[([^]]*)\]")
    for name, body in pattern.findall(run.stdout):
        axioms = tuple(part.strip() for part in body.split(",") if part.strip())
        found[name] = axioms

    if args.inject_fourth_axiom and DECLS[0] in found:
        found[DECLS[0]] = found[DECLS[0]] + ("Verifier.injected",)

    missing = [name for name in DECLS if name not in found]
    extras = [name for name in found if name.startswith("Collatz.l393") and name not in DECLS]
    wrong = {name: found.get(name) for name in DECLS if found.get(name) != ALLOWED}

    print(f"EXPECTED_DECLARATIONS={len(DECLS)}")
    print(f"PARSED_DECLARATIONS={len(found)}")
    print("EXPECTED_AXIOMS=" + ",".join(ALLOWED))
    print("MISSING=" + (",".join(missing) if missing else "none"))
    print("EXTRA_L393=" + (",".join(extras) if extras else "none"))
    if wrong:
        for name, axioms in wrong.items():
            print(f"AXIOM_MISMATCH {name}={axioms}")
        print("AXIOM_PROBE=FAIL")
        return 1
    if missing or extras or len(found) != len(DECLS):
        print("AXIOM_PROBE=FAIL")
        return 1
    print("AXIOM_PROBE=PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
