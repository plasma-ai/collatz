#!/usr/bin/env python3
"""Mutation audit for all three frozen lot-6 evidence executables."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Mutation:
    label: str
    script: str
    old: str
    new: str


MUTATIONS = (
    Mutation(
        "main_product_ceiling",
        "main.py",
        'check("2*lambda = log2(9/4) < 2 (exact integers)", 9 < 16, f"9 < 16")',
        'check("2*lambda = log2(9/4) < 2 (exact integers)", 16 < 9, f"16 < 9")',
    ),
    Mutation(
        "main_best_K0",
        "main.py",
        'first == 3, f"table={best}"',
        'first == 2, f"table={best}"',
    ),
    Mutation(
        "main_periodic_control",
        "main.py",
        "not all(complexity(periodic, K) >= K + 1 for K in range(1, 40))",
        "all(complexity(periodic, K) >= K + 1 for K in range(1, 40))",
    ),
    Mutation(
        "main_edge_boundary",
        "main.py",
        "not any(2**K + 1 > 2**v + 1 for K in range(1, v))",
        "not any(2**K + 1 > 2 ** (v - 1) for K in range(1, v))",
    ),
    Mutation(
        "rate_gamma_control",
        "rate_ceiling.py",
        "and 2**3 <= 3**2,",
        "and 2**3 > 3**2,",
    ),
    Mutation(
        "rate_best_K0",
        "rate_ceiling.py",
        "K0best==3 and not tbl[1] and not tbl[2]",
        "K0best==2 and not tbl[1] and not tbl[2]",
    ),
    Mutation(
        "firing_periodic_control",
        "firing_window.py",
        "not all(comp(per,K)>=K+1 for K in range(1,40))",
        "all(comp(per,K)>=K+1 for K in range(1,40))",
    ),
    Mutation(
        "firing_rate_floor",
        "firing_window.py",
        "min(r[2] for r in rows) >= 3",
        "min(r[2] for r in rows) >= 5",
    ),
)


def first_failure(output: str) -> str:
    for line in output.splitlines():
        if line.startswith(("FAIL", "RATE_CEILING FAIL", "FIRING_WINDOW FAIL")):
            return line
    return "<no named FAIL line>"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--evidence-dir", required=True, type=Path)
    parser.add_argument("--python", required=True, type=Path)
    args = parser.parse_args()
    evidence_dir = args.evidence_dir.resolve()
    interpreter = args.python.resolve()

    failures: list[str] = []
    with tempfile.TemporaryDirectory(prefix="lot6_mutations_") as temporary:
        base = Path(temporary)
        for mutation in MUTATIONS:
            case = base / mutation.label
            shutil.copytree(evidence_dir, case)
            source_path = case / mutation.script
            source = source_path.read_text()
            count = source.count(mutation.old)
            if count != 1:
                failures.append(
                    f"{mutation.label}: replacement_count={count}"
                )
                continue
            source_path.write_text(source.replace(mutation.old, mutation.new))
            command = [str(interpreter), mutation.script]
            if mutation.script == "main.py":
                command.append(str(case / "output"))
            result = subprocess.run(
                command,
                cwd=case,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                check=False,
                timeout=120,
            )
            named = first_failure(result.stdout)
            killed = result.returncode != 0 and named != "<no named FAIL line>"
            print(
                f"MUTATION label={mutation.label}"
                f" script={mutation.script}"
                f" exit={result.returncode}"
                f" killed={int(killed)}"
                f" witness={named}"
            )
            if not killed:
                failures.append(mutation.label)

    if failures:
        print("LOT6_MUTATION_AUDIT_FAIL " + ",".join(failures))
        return 1
    print(f"LOT6_MUTATION_AUDIT_PASS killed={len(MUTATIONS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
