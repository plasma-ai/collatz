#!/usr/bin/env python3
"""Re-run, but never import, L573's frozen author evidence."""

from __future__ import annotations

import argparse
import ast
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

from common import PIN, frozen_claim


# Digest of the regenerated class table: the expected value of a
# deterministic computation shared with the author evidence, not a pin of
# a repository file (the table is regenerated, never committed).
EXPECTED_DIGEST = (
    "ef716079c10408d1b3d671323c19993f767e025ed27025aecbe46c7aa2af3cef"
)
EXPECTED_ROWS = 337_651
EXPECTED_HEADER = (
    "h\tt\tlo_r\thi_r\texception_mod_17218216"
    "\ttotal\texceptional\texcluded"
)


def static_check_sites(source: str) -> int:
    tree = ast.parse(source)
    return sum(
        1
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "checks"
        and node.func.attr == "check"
    )


def reproduction_accepts(
    *,
    returncode: int,
    stdout: str,
    expected_count: int,
    digest: str,
    rows: int,
    header: str,
) -> bool:
    pass_count = sum(line.startswith("PASS  ") for line in stdout.splitlines())
    return (
        returncode == 0
        and stdout.rstrip().endswith("ALL CHECKS PASS")
        and pass_count == expected_count
        and digest == EXPECTED_DIGEST
        and rows == EXPECTED_ROWS
        and header == EXPECTED_HEADER
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--controls", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    out_dir = args.out_dir.resolve()
    generated = out_dir / "generated"
    generated.mkdir(parents=True, exist_ok=True)
    with frozen_claim(args.repo_root) as claim:
        script = claim / "evidence" / "main.py"
        source = script.read_text()
        site_count = static_check_sites(source)
        result = subprocess.run(
            [
                sys.executable,
                str(script),
                "--out-dir",
                str(generated),
            ],
            cwd=script.parent,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=300,
            check=False,
        )
    stdout_path = out_dir / "author_stdout.txt"
    stdout_path.write_text(result.stdout)
    table = generated / "classes.tsv"
    if table.exists():
        table_bytes = table.read_bytes()
        digest = sha256(table_bytes).hexdigest()
        lines = table_bytes.splitlines()
        rows = len(lines)
        header = lines[0].decode() if lines else ""
    else:
        digest, rows, header = "", 0, ""
    pass_count = sum(
        line.startswith("PASS  ") for line in result.stdout.splitlines()
    )
    accepted = reproduction_accepts(
        returncode=result.returncode,
        stdout=result.stdout,
        expected_count=site_count,
        digest=digest,
        rows=rows,
        header=header,
    )
    if not accepted:
        print(
            "FAIL  frozen author evidence mismatch: "
            f"returncode={result.returncode}; sites={site_count}; "
            f"printed_PASS={pass_count}; digest={digest}; rows={rows}; "
            f"header={header!r}"
        )
        print(f"stdout={stdout_path}")
        return 1
    print(
        "PASS  frozen author evidence: "
        f"{pass_count} PASS rows from {site_count} static check sites; "
        "ALL CHECKS PASS"
    )
    print(f"PASS  classes.tsv sha256={digest}; rows={rows}; header={header!r}")
    print(f"stdout={stdout_path}")
    if args.controls:
        wrong_count_rejected = not reproduction_accepts(
            returncode=result.returncode,
            stdout=result.stdout,
            expected_count=site_count - 1,
            digest=digest,
            rows=rows,
            header=header,
        )
        marker_removed = result.stdout.replace("ALL CHECKS PASS", "CHECK FAILURE")
        bad_marker_rejected = not reproduction_accepts(
            returncode=result.returncode,
            stdout=marker_removed,
            expected_count=site_count,
            digest=digest,
            rows=rows,
            header=header,
        )
        if not (wrong_count_rejected and bad_marker_rejected):
            print("CONTROL FAILURE: corrupted reproduction metadata was accepted")
            return 1
        print("CONTROL FLIPPED  planted 30-row inventory is rejected")
        print("CONTROL FLIPPED  corrupted final success marker is rejected")
        print("ALL PLANTED CONTROLS FLIPPED")
    print(f"frozen pin={PIN}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, subprocess.SubprocessError, SyntaxError) as error:
        print(f"AUTHOR REPRODUCTION FAILURE: {error}")
        raise SystemExit(1)
