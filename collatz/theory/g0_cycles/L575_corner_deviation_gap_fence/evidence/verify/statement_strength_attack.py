#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Reproduce the frozen L575 statement-strength refutation.

This is an attack leg, so exit zero means that the advertised false sentence
was found in the pinned artifact and disproved by exact integer arithmetic.
It reads the source from ``git archive`` at the frozen pin, never from the
working tree.
"""

from __future__ import annotations

import argparse
import io
import subprocess
import tarfile
from pathlib import Path


# Not rerun; the text of that date is not retained.
PIN = "2026-07-30T03:05:19Z"
CLAIM_PATH = "math/g0_cycles/L575_corner_deviation_gap_fence"
TARGET = f"{CLAIM_PATH}/evidence/util/gap_bound.py"
FALSE_SENTENCE = (
    "vacuity: Theorem G needs s_2 >= 150 > 114 -- no candidate can satisfy it"
)
FLOOR_T = 11_235_001_691_093_021_257_301


def archived_text(repo_root: Path) -> str:
    result = subprocess.run(
        ["git", "archive", "--format=tar", PIN, CLAIM_PATH],
        cwd=repo_root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.decode("utf-8", errors="replace"))
    with tarfile.open(fileobj=io.BytesIO(result.stdout), mode="r:") as archive:
        member = archive.getmember(TARGET)
        extracted = archive.extractfile(member)
        if extracted is None:
            raise RuntimeError(f"could not extract {TARGET}")
        return extracted.read().decode("utf-8")


def exact_threshold_is_139() -> tuple[bool, int, int]:
    # For the certified bracket FLOOR_T < T < FLOOR_T+1, failure at 138
    # follows even from the lower endpoint and success at 139 follows even
    # from the upper endpoint.
    margin_138 = 3**138 - 200 * FLOOR_T * 2**138
    margin_139 = 3**139 - 200 * (FLOOR_T + 1) * 2**139
    return margin_138 <= 0 < margin_139, margin_138, margin_139


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument(
        "--controls",
        action="store_true",
        help="also show that correcting 150 to 139 removes this attack",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source = archived_text(args.repo_root.resolve())
    threshold_ok, margin_138, margin_139 = exact_threshold_is_139()
    sentence_found = FALSE_SENTENCE in source

    print(f"PIN: {PIN}")
    print(f"TARGET: {TARGET}")
    print(f"FALSE SENTENCE FOUND: {sentence_found}")
    print(f"s=138 lower-end margin 3^s-200*T_floor*2^s: {margin_138}")
    print(f"s=139 upper-end margin 3^s-200*(T_floor+1)*2^s: {margin_139}")
    print(f"EXACT THRESHOLD IS 139: {threshold_ok}")

    if not sentence_found or not threshold_ok:
        print("ATTACK FAILED: frozen false surface or exact witness was not reproduced")
        return 1

    print(
        "REFUTED SURFACE: the pinned sentence says Theorem G needs s_2>=150, "
        "but for J=2 the certified bracket makes G2 hold at s_2=139 and "
        "fail at s_2=138"
    )

    if args.controls:
        corrected = source.replace(
            FALSE_SENTENCE,
            "vacuity: exact Theorem-G (G2) forces s_2 >= 139 > 114; "
            "the uniform sufficient staircase starts at P_2 = 150",
        )
        if FALSE_SENTENCE in corrected:
            print("CONTROL FAILED: corrected in-memory fixture still triggers attack")
            return 1
        print(
            "CONTROL FLIPPED statement_strength_attack: correcting the "
            "necessity threshold to 139 removes the attacked sentence"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
