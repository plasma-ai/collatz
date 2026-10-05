#!/usr/bin/env python3
"""Plant content mutations in main.py and require each to fail closed.

Targets the mutation-sensitive constants of the three sections: the (A,0)
closed form and expected doubleton (N1), the rho_A < 3 lift branch and the
junction membership of the intrinsic test (N2), and the spine/tight lift
tables (N3).  Mutated copies run in a temporary directory; the original
evidence script is read-only.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path


MUTATIONS = (
    (
        "A0_closed_form",
        "(0 if R in (0, 1) else (1 << A) - R)",
        "(0 if R in (0, 1) else (1 << A) + R)",
    ),
    (
        "A0_doubles_expectation",
        "if doubles != [(0, 1)] or big or not closed:",
        "if doubles != [(0, 2)] or big or not closed:",
    ),
    (
        "rhoA_lift_branch",
        "cands = [R] + ([(R + 1) % M] if rhoA + D < M else [])",
        "cands = [R] + ([(R + 1) % M] if rhoA + D <= M else [])",
    ),
    (
        "junction_membership",
        "if (min(Fs[Ap]) % (1 << A)) not in Fs[A]:",
        "if (min(Fs[Ap]) % (1 << A)) in Fs[A]:",
    ),
    (
        "spine_Q_threshold",
        "lossy = all(q >= 6 for *_, q in rows)",
        "lossy = all(q >= 7 for *_, q in rows)",
    ),
    (
        "tight_Q_expected",
        "tightQ = all((1 << A) // (D_of(A, 1)) == 1 for A in range(5, 30))",
        "tightQ = all((1 << A) // (D_of(A, 1)) == 2 for A in range(5, 30))",
    ),
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("output") / "mutation_audit.json",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source_path = Path(__file__).with_name("main.py")
    source = source_path.read_text()
    rows = []
    all_fired = True
    with tempfile.TemporaryDirectory(prefix="keyhole-intrinsics-mutations-") as td:
        root = Path(td)
        for name, old, new in MUTATIONS:
            count = source.count(old)
            if count != 1:
                row = {
                    "name": name,
                    "fired": False,
                    "reason": f"mutation token count {count}, expected 1",
                }
                rows.append(row)
                all_fired = False
                print("FAIL", name, row["reason"])
                continue
            mutated = source.replace(old, new, 1)
            script = root / f"{name}.py"
            script.write_text(mutated)
            proc = subprocess.run(
                [sys.executable, str(script)],
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                check=False,
            )
            named_failure = any(line.startswith("FAIL ") for line in proc.stdout.splitlines())
            fired = proc.returncode != 0 and named_failure
            row = {
                "name": name,
                "fired": fired,
                "returncode": proc.returncode,
                "named_failure": named_failure,
                "last_output_lines": proc.stdout.splitlines()[-6:],
            }
            rows.append(row)
            all_fired &= fired
            print(("PASS" if fired else "FAIL"), name, json.dumps(row))

    result = {
        "source": str(source_path),
        "mutations": rows,
        "all_fired": all_fired,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(("PASS" if all_fired else "FAIL"), "intrinsics mutation audit")
    print("WROTE", args.output)
    return 0 if all_fired else 1


if __name__ == "__main__":
    raise SystemExit(main())
