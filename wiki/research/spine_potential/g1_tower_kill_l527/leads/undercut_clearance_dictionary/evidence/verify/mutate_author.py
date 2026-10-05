#!/usr/bin/env python3
"""Plant live-path defects in the frozen UNDERCUT evidence and demand red."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    count = text.count(old)
    if count < 1:
        raise RuntimeError(f"mutation site absent in {path}: {old!r}")
    path.write_text(text.replace(old, new, 1))


def run_mutation(
    evidence: Path,
    output: Path,
    name: str,
    script: str,
    target: str,
    old: str,
    new: str,
    expected: str,
) -> tuple[str, str, int, str]:
    with tempfile.TemporaryDirectory(prefix=f"undercut_{name}_") as raw:
        copied = Path(raw) / "evidence"
        shutil.copytree(evidence, copied)
        replace_once(copied / target, old, new)
        proc = subprocess.run(
            [sys.executable, script],
            cwd=copied,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
        output.mkdir(parents=True, exist_ok=True)
        (output / f"{name}.txt").write_text(proc.stdout)
        (output / f"{name}.rc").write_text(f"{proc.returncode}\n")
        if expected == "red" and proc.returncode == 0:
            raise AssertionError(f"mutation {name} unexpectedly stayed green")
        if expected == "green-defect" and proc.returncode != 0:
            raise AssertionError(f"mutation {name} no longer exhibits the expected green defect")
        if expected not in {"red", "green-defect"}:
            raise RuntimeError(f"unknown expectation {expected!r}")
        last = proc.stdout.splitlines()[-1] if proc.stdout.splitlines() else "<empty>"
        return name, expected, proc.returncode, last


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("evidence", type=Path)
    parser.add_argument("--output-dir", type=Path,
                        default=Path(__file__).with_name("output") / "mutation_output")
    args = parser.parse_args()
    evidence = args.evidence.resolve()
    required = {
        "main.py",
        "independent_converge_check.py",
        "pd_block_chain.py",
    }
    if not evidence.is_dir() or not required.issubset(p.name for p in evidence.iterdir()):
        raise SystemExit(f"not the expected evidence directory: {evidence}")

    independent = "independent_converge_check.py"
    pd = "pd_block_chain.py"
    cases = [
        (
            "A_floor_for_ceil",
            independent,
            independent,
            'hh = (Q_s + 4) // 5 if mutate != "floor_for_ceil" else Q_s // 5',
            'hh = Q_s // 5 if mutate != "floor_for_ceil" else Q_s // 5',
            "red",
        ),
        (
            "A_drop_exit_rebase",
            independent,
            independent,
            'shift = 2 * h if mutate != "no_exit_rebase" else 0',
            'shift = 0 if mutate != "no_exit_rebase" else 0',
            "red",
        ),
        (
            "B_reverse_carry",
            independent,
            independent,
            "prod_f *= 1 + Fraction(2**g_u - 1, 3**D_u * m_u)",
            "prod_f *= 1 - Fraction(2**g_u - 1, 3**D_u * m_u)",
            "red",
        ),
        (
            "C_corrupt_wash",
            independent,
            independent,
            "assert lhsC < rhsC,",
            "assert lhsC < rhsC / 2,",
            "red",
        ),
        (
            "D_corrupt_toll",
            independent,
            independent,
            "assert lhsD >= rhsD,",
            "assert lhsD >= 2 * rhsD,",
            "red",
        ),
        (
            "i_floor_prefix_predicate",
            pd,
            pd,
            "want = (5 * depth >= Q)",
            "want = (depth >= Q // 5)",
            "red",
        ),
        (
            "ii_corrupt_attainment",
            pd,
            pd,
            "assert Q1 == 3 * D2 - 2 * tau,",
            "assert Q1 == 3 * D2 - 2 * tau + 1,",
            "red",
        ),
        (
            "iii_four_J",
            pd,
            pd,
            "assert S1 - S2 == 5 * J + s,",
            "assert S1 - S2 == 4 * J + s,",
            "red",
        ),
        (
            "iv_drop_refund",
            pd,
            pd,
            "rhs = Fraction(m1 ** 3 * 3 ** (3 * (D1 + O)) * 2 ** (5 * J + s)) * f3",
            "rhs = Fraction(m1 ** 3 * 3 ** (3 * (D1 + O))) * f3",
            "red",
        ),
        (
            "v_corrupt_telescope",
            pd,
            pd,
            "* 2 ** (5 * orbit_J + orbit_s)) * prodf3",
            "* 2 ** (5 * orbit_J + orbit_s + 1)) * prodf3",
            "red",
        ),
        (
            "main_rejects_bad_PASS",
            "main.py",
            independent,
            'print("INDEPENDENT CONVERGE CHECK PASS")',
            'print("INDEPENDENT CONVERGE CHECK FAIL")',
            "red",
        ),
        (
            "ungated_pd_mutation_count",
            "main.py",
            pd,
            "tallies['mut_d'] += 1",
            "tallies['mut_d'] += 0",
            "green-defect",
        ),
    ]

    rows = []
    for case in cases:
        rows.append(run_mutation(evidence, args.output_dir, *case))
    manifest = args.output_dir / "manifest.tsv"
    manifest.write_text(
        "case\texpected\trc\tlast_line\n"
        + "".join(
            f"{name}\t{expected}\t{rc}\t{last}\n"
            for name, expected, rc, last in rows
        )
    )
    print("UNDERCUT AUTHOR MUTATION GATES PASS")
    print(manifest.read_text(), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
