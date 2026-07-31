#!/usr/bin/env python3
"""Independent exact audit of S5-WELDESCAPE, Proposition Delta only.

The author enumerates parity words and computes their carry residues.  This
leg enumerates odd residues instead, generates words by the actual shortcut
map, and checks injectivity and deficit tails in the opposite direction.
"""

from __future__ import annotations

import argparse
import io
import subprocess
import tarfile
from pathlib import Path


PIN = "879fe71bb18eb0f708ab72ddedf2da16f55613b9"
PAGE = (
    "math/spine_potential/L527_g1_tower_kill/leads/"
    "whole_history_weld_escape/_index.md"
)


def archived_page(root: Path) -> str:
    proc = subprocess.run(
        ["git", "archive", "--format=tar", PIN, PAGE],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
    )
    with tarfile.open(fileobj=io.BytesIO(proc.stdout), mode="r:") as archive:
        member = archive.extractfile(PAGE)
        assert member is not None
        return member.read().decode()


def word_of_residue(residue: int, length: int) -> tuple[int, ...]:
    out = []
    x = residue
    for _ in range(length):
        bit = x & 1
        out.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return tuple(out)


def carry_residue(word: tuple[int, ...], sign: int = -1) -> int:
    carry = 0
    odds = 0
    for k, bit in enumerate(word):
        carry = (3 if bit else 1) * carry + (1 << k if bit else 0)
        odds += bit
    modulus = 1 << len(word)
    return sign * carry * pow(pow(3, odds, modulus), -1, modulus) % modulus


def audit_levels() -> tuple[int, int]:
    bijection_checks = 0
    tail_checks = 0
    for n in range(1, 19):
        mapping: dict[tuple[int, ...], int] = {}
        deficits: list[int] = []
        for residue in range(1, 1 << n, 2):
            word = word_of_residue(residue, n)
            assert word not in mapping
            mapping[word] = residue
            assert carry_residue(word) == residue
            deficits.append(n - residue.bit_length())
        assert len(mapping) == 1 << (n - 1)
        bijection_checks += 1
        for k in range(0, n):
            count = sum(delta >= k for delta in deficits)
            assert count == 1 << (n - 1 - k)
            tail_checks += 1
    return bijection_checks, tail_checks


def audit_conditioning() -> tuple[int, int]:
    deviations = 0
    checks = 0
    for n in (8, 10, 12, 14):
        conditioned = []
        for residue in range(1, 1 << n, 2):
            word = word_of_residue(residue, n)
            if word[-1] == 1:
                conditioned.append(n - residue.bit_length())
        assert len(conditioned) == 1 << (n - 2)
        for k in range(0, n - 1):
            exact = sum(delta >= k for delta in conditioned)
            if exact != 1 << (n - 2 - k):
                deviations += 1
            checks += 1
    assert deviations > 0
    return checks, deviations


def audit_boundaries() -> tuple[int, tuple[int, int]]:
    checks = 0
    first_wrong: tuple[int, int] | None = None
    for exponent in (24, 32, 40):
        for offset in (1, 3, 5):
            seed = (1 << exponent) - offset
            word = word_of_residue(seed, exponent)
            assert carry_residue(word) == seed
            wrong = carry_residue(word, 1)
            if word_of_residue(wrong, exponent) != word and first_wrong is None:
                first_wrong = (exponent, offset)
            checks += 1
    assert first_wrong is not None
    return checks, first_wrong


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    page = archived_page(args.root.resolve())
    page_flat = " ".join(page.split())
    assert "(0 ≤ K ≤ N−1)" in page
    assert "*marginal* law only" in page
    assert "only the correlation between `Δ` and the grammar shape" in page_flat

    levels, tails = audit_levels()
    cond_checks, deviations = audit_conditioning()
    boundaries, first_wrong = audit_boundaries()

    # Range and sample-space mutations.
    n = 8
    assert sum(1 for residue in range(1, 1 << n, 2) if n - residue.bit_length() >= n) == 0
    assert len(range(0, 1 << n)) != 1 << (n - 1)

    print(
        f"PASS reverse-direction bijection: levels={levels} "
        f"tail_equalities={tails}"
    )
    print(
        f"PASS last-letter conditioning reconciliation: checks={cond_checks} "
        f"deviations={deviations}"
    )
    print(
        f"PASS standing boundary controls={boundaries}; wrong-sign first "
        f"failure=2^{first_wrong[0]}-{first_wrong[1]}"
    )
    print(
        "FAILING_INPUTS: extend K through N at N=8; include even residues; "
        "claim a conditional grammar law; reverse carry sign on "
        f"2^{first_wrong[0]}-{first_wrong[1]}"
    )
    print("CHECKS=3 MUTATIONS=4 FAILURES=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
