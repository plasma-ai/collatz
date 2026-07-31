#!/usr/bin/env python3
"""Exhibit author evidence rows whose false content still exits zero."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def mutate_once(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    if text.count(old) != 1:
        raise AssertionError(f"mutation carrier not unique in {path.name}: {old!r}")
    path.write_text(text.replace(old, new))


def accepted(
    source: Path,
    scratch: Path,
    old: str,
    new: str,
    args: list[str],
    required: str,
) -> str:
    target_dir = scratch / source.stem
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / source.name
    shutil.copy2(source, target)
    mutate_once(target, old, new)
    result = subprocess.run(
        [sys.executable, str(target), *args],
        cwd=target_dir,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=90,
        check=False,
    )
    (target_dir / "mutation.out").write_text(result.stdout)
    if result.returncode != 0 or required not in result.stdout:
        raise AssertionError(
            f"author mutation was not silently accepted for {source.name}: "
            f"rc={result.returncode}, required={required!r}"
        )
    return f"{source.name}:rc=0:{required}"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--scratch", required=True, type=Path)
    args = parser.parse_args()
    args.root = args.root.resolve()
    args.scratch = args.scratch.resolve()
    base = (
        args.root
        / "math/spine_potential/L526_no_nontrivial_t_cycles/doors/"
        "corner_window/evidence/block_compression"
    )
    if args.scratch.exists():
        shutil.rmtree(args.scratch)
    args.scratch.mkdir(parents=True)

    findings = []
    findings.append(
        accepted(
            base / "ifs_interval.py",
            args.scratch,
            'depth_error = (max(m["r"] for m in maps) ** 91) * (hi - lo)',
            "depth_error = GAP * 2",
            [str(args.scratch / "ifs_output")],
            "must be << 4*delta",
        )
    )
    findings.append(
        accepted(
            base / "ifs_depth20.py",
            args.scratch,
            "for k1 in (20, 21, 22):",
            "for k1 in ():",
            [],
            "band top H0",
        )
    )
    findings.append(
        accepted(
            base / "full_modulus_congruence.py",
            args.scratch,
            "bad = agree = zero_cases = 0",
            "bad = agree = zero_cases = 1",
            [],
            "RESULT FAIL",
        )
    )
    findings.append(
        accepted(
            base / "block_compression.py",
            args.scratch,
            "in_band += int(band)",
            "in_band += 2 * int(band)",
            [str(args.scratch / "block_output")],
            "BLOCK COMPRESSION PASS: 0 failures",
        )
    )

    membership_source = (base / "comb_membership.py").read_text()
    if "65,536 members" not in membership_source or "for idx in range(4**4)" not in membership_source:
        raise AssertionError("membership count-mismatch carriers changed")
    print("FINDING evidence_gate_mutations " + " | ".join(findings))
    print(
        "FINDING membership_reproducibility source docstring says 65,536 "
        "depth-4 members, executable loop and printed row cover 4^4=256"
    )


if __name__ == "__main__":
    main()
