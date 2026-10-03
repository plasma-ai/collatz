#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Exhibit the false 2^30 numerical sentence in frozen L574.

The predecessor-refutation page displays the full q-power upper bound

    2^74 ((2/3)^28 + 2(2/3)^400) + 1/2

and then says that "the exact rational value is below 2^30".  The displayed
quantity is below 2^58, as needed, but is strictly above 2^30.  The control
changes only the claimed exponent to 58 and must remove the attack.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path
import subprocess


# Not rerun; the text of that date is not retained.
COMMIT = "2026-07-30T03:05:19Z"
PATH = (
    "math/g0_cycles/L574_corner_unit_interval_certificate/_refutation.md"
)


def frozen_text(repo_root: Path) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo_root), "show", f"{COMMIT}:{PATH}"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        # Hang guard on the git helper, not on the mathematics.
        timeout=60,
    )
    return result.stdout


def run(repo_root: Path, controls: bool) -> int:
    text = frozen_text(repo_root.resolve())
    needle = "the exact rational value is below 2^30"
    if needle not in text:
        raise AssertionError("frozen sentence not found")
    if controls:
        text = text.replace(needle, "the exact rational value is below 2^58", 1)

    q = Fraction(2, 3)
    displayed_value = 2**74 * (q**28 + 2 * q**400) + Fraction(1, 2)
    floor_value = displayed_value.numerator // displayed_value.denominator
    exponent = 58 if "the exact rational value is below 2^58" in text else 30
    sentence_true = displayed_value < 2**exponent

    if controls:
        if not sentence_true:
            raise AssertionError("corrected exponent did not remove attack")
        print("CONTROL FLIPPED: replacing only 2^30 by 2^58 makes the sentence true")
        print(f"floor(displayed_q_expression)={floor_value}")
        return 0

    if sentence_true:
        raise AssertionError("frozen numerical sentence unexpectedly true")
    print("REFUTATION EXHIBITED: frozen exact-value sentence is false")
    print(
        "claimed=displayed q-power expression < 2^30; "
        f"actual_floor={floor_value}; actual_between_2^57_and_2^58="
        f"{2**57 < displayed_value < 2**58}"
    )
    return 0


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser()
    result.add_argument("--repo-root", type=Path, required=True)
    result.add_argument("--controls", action="store_true")
    return result


if __name__ == "__main__":
    arguments = parser().parse_args()
    raise SystemExit(run(arguments.repo_root, arguments.controls))
