#!/usr/bin/env python3
"""Re-extract the frozen subjects and rerun every author gate used in lots 1–2."""

from __future__ import annotations

import hashlib
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path


PIN = "9b36b5b9bea603d9a4b19902368e6f029dd66905"
NODE = Path(__file__).resolve().parents[1]
ROOT = NODE.parents[1]
ARTIFACT = NODE / "tmp" / "artifact"
SUBJECTS = (
    "math/spine_potential/L528_g2_prime_top_density_kill/leads/"
    "general_orbit_cardinality_criterion",
    "math/spine_potential/L528_g2_prime_top_density_kill/leads/"
    "shift_coordinate_constant2_kill",
    "math/g2_divergence/L568_coset_minimum_reduction/leads/"
    "periodic_conductor_order_import",
)
GATES = (
    (
        "lot1/author_shift_gate.log",
        SUBJECTS[1] + "/evidence/main.py",
        30,
    ),
    (
        "lot1/author_order_import_gate.log",
        SUBJECTS[2] + "/evidence/main.py",
        30,
    ),
    (
        "lot2/author_main_gate.log",
        SUBJECTS[0] + "/evidence/main.py",
        120,
    ),
    (
        "lot2/author_extension_gate.log",
        SUBJECTS[0] + "/evidence/extension_main.py",
        30,
    ),
    (
        "lot2/author_t7_gate.log",
        SUBJECTS[0] + "/evidence/t7_main.py",
        30,
    ),
)


def extract() -> None:
    ARTIFACT.mkdir(parents=True, exist_ok=True)
    archive = subprocess.Popen(
        ["git", "archive", PIN, *SUBJECTS],
        cwd=ROOT,
        stdout=subprocess.PIPE,
    )
    assert archive.stdout is not None
    try:
        unpack = subprocess.run(
            ["tar", "-x", "-C", str(ARTIFACT)],
            stdin=archive.stdout,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=30,
            check=False,
        )
    finally:
        archive.stdout.close()
    archive_code = archive.wait(timeout=30)
    assert archive_code == 0, ("git archive failed", archive_code)
    assert unpack.returncode == 0, ("tar extraction failed", unpack.stdout)


def rerun(log_name: str, relative_gate: str, timeout: int) -> None:
    gate = ARTIFACT / relative_gate
    assert gate.is_file(), gate
    digest = hashlib.sha256(gate.read_bytes()).hexdigest()
    command = [sys.executable, "-u", str(gate.relative_to(ROOT))]
    started = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    then = time.monotonic()
    result = subprocess.run(
        command,
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=timeout,
        check=False,
    )
    elapsed = round(time.monotonic() - then)
    version = subprocess.run(
        [sys.executable, "--version"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=True,
    ).stdout.strip()
    display_command = " ".join(
        [sys.executable, "-u", str(gate.relative_to(ROOT))]
    )
    log = NODE / "harness" / log_name
    log.write_text(
        f"command: {display_command}\n"
        f"sha256: {digest}\n"
        f"python: {version}\n"
        f"started_utc: {started}\n"
        f"{result.stdout}"
        f"runtime_seconds: {elapsed}\n"
        f"exit_code: {result.returncode}\n",
        encoding="utf-8",
    )
    print(f"{log.relative_to(NODE)}: exit={result.returncode}, seconds={elapsed}")
    if result.returncode != 0:
        raise RuntimeError(f"author gate failed; inspect {log.relative_to(NODE)}")


def main() -> None:
    extract()
    for gate in GATES:
        rerun(*gate)
    print("PASS all five pinned author gates")


if __name__ == "__main__":
    main()
