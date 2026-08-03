#!/usr/bin/env python3
"""Run the complete 2.12 two-block candidate evidence suite."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        default=str(HERE / "aggregate_output"),
        help="fresh artifact destination",
    )
    return parser.parse_args()


def run(
    name: str,
    command: list[str],
    out: Path,
    expected_zero: bool,
) -> dict[str, object]:
    completed = subprocess.run(command, text=True, capture_output=True, check=False)
    (out / f"{name}.stdout").write_text(completed.stdout)
    (out / f"{name}.stderr").write_text(completed.stderr)
    passed = (completed.returncode == 0) == expected_zero
    return {
        "name": name,
        "command": command,
        "returncode": completed.returncode,
        "expected_zero": expected_zero,
        "pass": passed,
    }


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    args = parse_args()
    out = Path(args.output_dir).resolve()
    out.mkdir(parents=True, exist_ok=True)
    py = sys.executable
    rows: list[dict[str, object]] = []

    rows.append(
        run(
            "base",
            [py, str(HERE / "two_block_kill.py"), str(out / "base")],
            out,
            True,
        )
    )
    rows.append(
        run(
            "independent",
            [py, str(HERE / "independent_audit.py"), str(out / "independent")],
            out,
            True,
        )
    )
    rows.append(
        run(
            "twin",
            [py, str(HERE / "twin_certificate.py"), str(out / "twin")],
            out,
            True,
        )
    )

    for mutant in ("bad_identity", "no_minimum", "sign_blind"):
        rows.append(
            run(
                f"mutant_{mutant}",
                [
                    py,
                    str(HERE / "two_block_kill.py"),
                    str(out / f"mutant_{mutant}"),
                    "--mutant",
                    mutant,
                ],
                out,
                False,
            )
        )
    rows.append(
        run(
            "mutant_plus_transport",
            [
                py,
                str(HERE / "twin_certificate.py"),
                str(out / "mutant_plus_transport"),
                "--mutant",
                "plus_transport",
            ],
            out,
            False,
        )
    )

    env = os.environ.copy()
    env["PYTHONPYCACHEPREFIX"] = str(out / "pycache")
    compiled = subprocess.run(
        [
            py,
            "-m",
            "py_compile",
            str(HERE / "two_block_kill.py"),
            str(HERE / "independent_audit.py"),
            str(HERE / "twin_certificate.py"),
            str(HERE / "run_all.py"),
        ],
        text=True,
        capture_output=True,
        check=False,
        env=env,
    )
    (out / "py_compile.stdout").write_text(compiled.stdout)
    (out / "py_compile.stderr").write_text(compiled.stderr)
    rows.append(
        {
            "name": "py_compile",
            "command": ["python", "-m", "py_compile", "<four scripts>"],
            "returncode": compiled.returncode,
            "expected_zero": True,
            "pass": compiled.returncode == 0,
        }
    )

    # Byte-for-byte deterministic result surfaces.
    rows.append(
        run(
            "base_rerun",
            [py, str(HERE / "two_block_kill.py"), str(out / "base_rerun")],
            out,
            True,
        )
    )
    deterministic = (
        (out / "base" / "result.json").read_bytes()
        == (out / "base_rerun" / "result.json").read_bytes()
    )
    rows.append(
        {
            "name": "base_result_determinism",
            "command": ["byte-compare", "base/result.json", "base_rerun/result.json"],
            "returncode": 0 if deterministic else 1,
            "expected_zero": True,
            "pass": deterministic,
        }
    )

    passed = all(bool(row["pass"]) for row in rows)
    aggregate = {
        "result": "PASS" if passed else "FAIL",
        "python": sys.version,
        "rows": rows,
    }
    (out / "aggregate_result.json").write_text(json.dumps(aggregate, indent=2) + "\n")

    hash_rows: list[str] = []
    for path in sorted(p for p in out.rglob("*") if p.is_file()):
        if path.name == "SHA256SUMS":
            continue
        hash_rows.append(f"{sha256(path)}  {path.relative_to(out)}")
    (out / "SHA256SUMS").write_text("\n".join(hash_rows) + "\n")

    for row in rows:
        print(
            f"{row['name']}: rc={row['returncode']} "
            f"expected_zero={row['expected_zero']} pass={row['pass']}"
        )
    print("AGGREGATE RESULT", aggregate["result"])
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())

