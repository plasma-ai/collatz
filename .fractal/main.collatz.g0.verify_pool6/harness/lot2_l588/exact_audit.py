#!/usr/bin/env python3
"""Fresh exact audit of frozen L588 at the commissioned pin.

The harness imports no candidate module.  It has three legs:

1. cross-read the repaired statement, proof, and every actual consumer;
2. reproduce word/integer faithfulness on a word-first finite inventory,
   generating odd residue classes from compositions rather than iterating
   starting values forward;
3. compare the adopted keeper index's advertised control count with the
   literal runner and README.

``VERDICT=PASS`` means the observations in the verifier report were reproduced.
It does not mean L588 passed: the third leg deliberately reproduces the exact
reproducibility-note defect on which the pinned dossier is refuted-as-stated.
"""

from __future__ import annotations

import argparse
import io
import re
import subprocess
import tarfile
import tempfile
from itertools import combinations
from math import comb
from pathlib import Path


PIN = "f5846e4a723a0204af3de740b1ea7deb75f726ec"
LOT = "math/g0_cycles/L588_corner_window_word_faithfulness"
X_WORD = 8_320_000_000_000_000_000_000
WINDOW_MIN = 11_235_001_691_093_021_257_303
X_STAR = 17_233_559_145_553_948_757_361
J_STAR = 137_528_045_312
CONSUMERS = (
    "math/g0_cycles/L619_corner_prefix_budget_exclusion/_index.md",
    "math/g0_cycles/L619_corner_prefix_budget_exclusion/_proof.md",
    "math/spine_potential/L526_no_nontrivial_t_cycles/routes/"
    "return_time_census_path/_index.md",
    "math/spine_potential/L526_no_nontrivial_t_cycles/routes/"
    "return_time_census_path/evidence/corner_block_tiling/census_port.py",
)


def checked_root(argument: str) -> Path:
    """Require an explicit repository root and verify it against Git."""

    root = Path(argument).resolve()
    actual = Path(
        subprocess.check_output(
            ["git", "-C", str(root), "rev-parse", "--show-toplevel"], text=True
        ).strip()
    ).resolve()
    if actual != root:
        raise ValueError(f"--root must be the Git toplevel: got {root}, expected {actual}")
    return root


def extract_frozen(root: Path, destination: Path) -> Path:
    paths = (LOT,) + CONSUMERS
    archive = subprocess.check_output(
        ["git", "-C", str(root), "archive", "--format=tar", PIN, *paths]
    )
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as bundle:
        bundle.extractall(destination, filter="data")
    return destination


def line_number(text: str, needle: str) -> int:
    for number, line in enumerate(text.splitlines(), 1):
        if needle in line:
            return number
    return 0


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def forward_word(x: int, steps: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Literal odd-map route, used only to verify word-first residue output."""

    word: list[int] = []
    values: list[int] = []
    for _ in range(steps):
        z = 3 * x + 1
        letter = v2(z)
        x = z >> letter
        word.append(letter)
        values.append(x)
    return tuple(word), tuple(values)


def compositions(total: int, length: int):
    """All positive compositions, in cut-position order."""

    if length == 1:
        yield (total,)
        return
    for cuts in combinations(range(1, total), length - 1):
        points = (0,) + cuts + (total,)
        yield tuple(points[i + 1] - points[i] for i in range(length))


def word_data(word: tuple[int, ...]) -> tuple[int, int, tuple[int, ...]]:
    """Return total height, rho, and cumulative heights from the word alone."""

    height = 0
    rho = 0
    cumulative: list[int] = []
    for letter in word:
        rho = 3 * rho + (1 << height)
        height += letter
        cumulative.append(height)
    return height, rho, tuple(cumulative)


def first_word_descent(cumulative: tuple[int, ...]) -> int | None:
    for j, height in enumerate(cumulative, 1):
        if (1 << height) > 3**j:
            return j
    return None


def repaired_surface_leg(
    frozen_root: Path, mutant: str
) -> tuple[bool, list[str]]:
    frozen = frozen_root / LOT
    card = (frozen / "_index.md").read_text(encoding="utf-8")
    proof = (frozen / "_proof.md").read_text(encoding="utf-8")
    l619_card = (
        frozen_root / CONSUMERS[0]
    ).read_text(encoding="utf-8")
    l619_proof = (
        frozen_root / CONSUMERS[1]
    ).read_text(encoding="utf-8")
    route = (
        frozen_root / CONSUMERS[2]
    ).read_text(encoding="utf-8")
    engine = (
        frozen_root / CONSUMERS[3]
    ).read_text(encoding="utf-8")

    qualifier = (
        "Consequently, for every odd x > X_w" in card
        and r"For the first-descent corollary, suppose \(x>X_w\)" in proof
    )
    if mutant == "drop-frame":
        qualifier = False

    x1_word, x1_values = forward_word(1, 12)
    x1_first_word = first_word_descent(tuple(sum(x1_word[:i]) for i in range(1, 13)))
    x1_first_integer = next(
        (j for j, value in enumerate(x1_values, 1) if value < 1), None
    )
    x1_old_counterexample = (
        x1_first_word == 1
        and x1_first_word < J_STAR
        and x1_first_integer is None
        and all(value == 1 for value in x1_values)
    )
    x1_excluded_now = qualifier and 1 <= X_WORD and not (WINDOW_MIN <= 1 <= X_STAR)

    display_line = line_number(
        card, r"\lfloor T'\rfloor=11235001691093021257301"
    )
    display_intact = display_line == 196
    exact_window_clearance = (
        WINDOW_MIN > X_WORD
        and 100 * WINDOW_MIN > 135 * X_WORD
        and X_STAR >= WINDOW_MIN
    )

    consumers_framed = all(
        (
            "L588's OPEN\n  candidate frame" in l619_card,
            "FENCED: not part of the minted claim" in l619_proof,
            "every\ncorner-window element satisfies" in l619_proof,
            r"for \(j \le 122\)" in l619_proof,
            "proper-prefix orbit\n   stays strictly above 8320000000000000000000"
            in route,
            "cycle minimum" in route,
            "k<=122, L588's candidate frame" in engine,
            "at candidate standing" in engine,
        )
    )

    passed = all(
        (
            qualifier,
            x1_old_counterexample,
            x1_excluded_now,
            display_intact,
            exact_window_clearance,
            consumers_framed,
        )
    )
    details = [
        f"statement_qualifier={qualifier}",
        f"x1_old_counterexample={x1_old_counterexample}",
        f"x1_excluded_by_repair={x1_excluded_now}",
        f"display_floor_line={display_line}",
        f"window_min_gt_Xw={WINDOW_MIN > X_WORD}",
        f"window_min_gt_1.35_Xw={100 * WINDOW_MIN > 135 * X_WORD}",
        f"all_actual_consumers_framed={consumers_framed}",
    ]
    return passed, details


def word_first_leg(mutant: str) -> tuple[bool, list[str]]:
    """Enumerate words first and derive their odd residue classes exactly.

    The candidate enumerates starting integers forward.  Here a positive
    composition is converted to its unique odd residue modulo ``2^(c+1)`` by

        3^j x + rho == 2^c (mod 2^(c+1)).

    The literal map is then used only as a cross-check on that independently
    generated class.  All lifts and comparisons are integer-exact.
    """

    extra_height = 8
    max_length = 8
    expected_rows = sum(comb(j + extra_height, j) for j in range(1, max_length + 1))
    rows = residue_failures = identity_failures = 0
    ascent_checks = framed_checks = first_descent_checks = 0
    predicate_failures = 0

    for j in range(1, max_length + 1):
        power3 = 3**j
        for total in range(j, j + extra_height + 1):
            for word in compositions(total, j):
                rows += 1
                height, rho, cumulative = word_data(word)
                modulus_exponent = height if mutant == "word-modulus" else height + 1
                modulus = 1 << modulus_exponent
                residue = (
                    ((1 << height) - rho)
                    * pow(power3, -1, modulus)
                ) % modulus
                if residue == 0 or residue % 2 == 0:
                    residue_failures += 1
                    continue

                observed_word, observed_values = forward_word(residue, j)
                if observed_word != word:
                    residue_failures += 1
                    continue
                if (1 << height) * observed_values[-1] != power3 * residue + rho:
                    identity_failures += 1

                lift_step = 1 << (height + 1)
                lift_count = max(0, (X_WORD - residue) // lift_step + 1)
                lifted = residue + lift_count * lift_step
                lifted_word, values = forward_word(lifted, j)
                if lifted_word != word:
                    residue_failures += 1
                    continue

                word_descent = (1 << height) > power3
                if not word_descent:
                    ascent_checks += 1
                    if not values[-1] > lifted:
                        predicate_failures += 1

                prefix_min = min((lifted,) + values[:-1])
                if prefix_min > X_WORD:
                    framed_checks += 1
                    if (values[-1] < lifted) != word_descent:
                        predicate_failures += 1

                first = first_word_descent(cumulative)
                if first == j:
                    first_descent_checks += 1
                    if not (
                        all(value > lifted for value in values[:-1])
                        and values[-1] < lifted
                    ):
                        predicate_failures += 1

    passed = all(
        (
            rows == expected_rows,
            residue_failures == 0,
            identity_failures == 0,
            predicate_failures == 0,
            ascent_checks > 0,
            framed_checks > 0,
            first_descent_checks > 0,
        )
    )
    details = [
        f"word_rows={rows}/{expected_rows}",
        f"residue_failures={residue_failures}",
        f"identity_failures={identity_failures}",
        f"ascent_checks={ascent_checks}",
        f"framed_checks={framed_checks}",
        f"first_descent_checks={first_descent_checks}",
        f"predicate_failures={predicate_failures}",
    ]
    return passed, details


def keeper_inventory_leg(
    frozen_root: Path, mutant: str
) -> tuple[bool, list[str]]:
    frozen = frozen_root / LOT / "evidence/verify"
    index = (frozen / "_index.md").read_text(encoding="utf-8")
    readme = (frozen / "README.md").read_text(encoding="utf-8")
    runner = (frozen / "run_all.sh").read_text(encoding="utf-8")
    frame_scope = (frozen / "frame_scope.py").read_text(encoding="utf-8")

    match = re.search(r"all four legs plus the (three|four) flipping controls", index)
    described = {"three": 3, "four": 4}[match.group(1)] if match else -1
    actual = len(re.findall(r"^run_fail\s", runner, flags=re.MULTILINE))
    readme_commands = len(re.findall(r"^python3 .* --control ", readme, flags=re.MULTILINE))
    if mutant == "coverage-repaired":
        described = actual

    stale_historical_comment = (
        "unqualified first-descent consequence" in frame_scope
        and "The frozen statement says, without an x>1" in frame_scope
    )
    exact_mismatch = described == 3 and actual == 4 and readme_commands == 4
    details = [
        f"keeper_index_described_controls={described}",
        f"runner_run_fail_rows={actual}",
        f"README_control_commands={readme_commands}",
        f"coverage_count_mismatch={exact_mismatch}",
        f"stale_unqualified_comment={stale_historical_comment}",
        "index_line="
        + str(line_number(index, "all four legs plus the three flipping controls")),
    ]
    return exact_mismatch, details


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root",
        required=True,
        help="explicit path to the repository Git toplevel",
    )
    parser.add_argument(
        "--mutant",
        choices=("none", "drop-frame", "word-modulus", "coverage-repaired"),
        default="none",
        help="plant one control that must turn exactly one named leg red",
    )
    args = parser.parse_args()

    root = checked_root(args.root)
    with tempfile.TemporaryDirectory(prefix="l588-frozen-") as directory:
        frozen_root = extract_frozen(root, Path(directory))
        legs = (
            ("repaired scope and consumers",)
            + repaired_surface_leg(frozen_root, args.mutant),
            ("disjoint word-first mathematics",)
            + word_first_leg(args.mutant),
            ("keeper inventory refutation",)
            + keeper_inventory_leg(frozen_root, args.mutant),
        )

    for name, passed, details in legs:
        print(f"{'PASS' if passed else 'FAIL'} LEG {name}")
        for detail in details:
            print(f"  {detail}")
    verdict = all(passed for _, passed, _ in legs)
    print(f"MUTANT={args.mutant}")
    if args.mutant == "none" and verdict:
        print("AUDIT_OUTCOME=REFUTED_AS_STATED")
    print(f"VERDICT={'PASS' if verdict else 'FAIL'}")
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
