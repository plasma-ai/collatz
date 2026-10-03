#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Dynamic failing-input attack on the frozen author's probe aggregator."""

from __future__ import annotations

import io
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

from common import format_result


# Not rerun; the text of that date is not retained.
PIN = "2026-07-30T21:38:42Z"
SUBJECT = (
    "math/g2_divergence/L568_coset_minimum_reduction/leads/"
    "zone_ii_statement/evidence"
)


def mutate_once(path: Path, old: str, new: str) -> None:
    source = path.read_text()
    assert source.count(old) == 1, (path, old)
    path.write_text(source.replace(old, new))


def run() -> list[str]:
    repo = Path(
        subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"], text=True
        ).strip()
    )
    archive = subprocess.check_output(["git", "archive", PIN, SUBJECT], cwd=repo)
    with tempfile.TemporaryDirectory(prefix="zone_ii_gate_") as temp:
        root = Path(temp)
        with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as tar:
            for member in tar.getmembers():
                member_path = Path(member.name)
                assert not member_path.is_absolute() and ".." not in member_path.parts
            tar.extractall(root, filter="data")
        evidence = root / SUBJECT
        mutate_once(
            evidence / "util/s2_refutation.py",
            "WITNESS = {5: 7, 6: 7, 7: 7, 8: 11}",
            "WITNESS = {5: 1, 6: 7, 7: 7, 8: 11}",
        )
        mutate_once(
            evidence / "util/rung5_exact_deep.py",
            "P = 36215055468                     # verified in s2_refutation_certificate.py",
            "P = 1                               # verifier failing input",
        )
        completed = subprocess.run(
            ["nice", "-n", "15", sys.executable, "main.py", "--quick"],
            cwd=evidence,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        output = completed.stdout

    assert "WITNESS x = 1" in output
    assert "CERTIFICATE VALID: False" in output
    assert "2^P mod D = 2 (must be 1)" in output
    assert "== probe s2_refutation: PASS" in output
    assert "== probe rung5_exact_deep: PASS" in output
    assert "zone_ii_statement evidence: ALL PROBES PASS" in output
    assert completed.returncode == 0
    return [
        format_result(
            "C4/C5",
            "REFUTED",
            "the evidence note that main.py exits 0 only if all five probes pass",
            "two load-bearing inputs are corrupted: the k=5 S2 witness becomes "
            "the anchor 1 and rung-5 P becomes 1. Output explicitly says "
            "`CERTIFICATE VALID: False` and `2^P mod D = 2 (must be 1)`, yet "
            "labels both probes PASS, prints ALL PROBES PASS, and exits 0",
            "WITNESS[5]=1 together with rung5_exact_deep P=1 in a fresh "
            "git-archive copy of the pinned artifact",
        )
    ]


if __name__ == "__main__":
    for line in run():
        print(line)
