#!/usr/bin/env python3
"""Independent audit of the frozen uck cross-reading pair.

``VERDICT=PASS`` means that this verifier's observations were reproduced.
It does not mean that the frozen pair passed: the artifact-support leg
deliberately detects the unsupported L328 closure sentence on which the
``refuted-as-stated`` report verdict rests.

The candidate engines are run only as subprocesses from a temporary extraction.
The disjoint census is cell-first and evaluates the carry from the block
identity; the candidate direct scan is parameter-first and builds every word.
"""

from __future__ import annotations

import argparse
import io
import json
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path


PIN = "f5846e4a723a0204af3de740b1ea7deb75f726ec"
FILING_LEDGER_COMMIT = "af14b43655ed4bcb77f5093f0f2a4a09d7467dcf"
DOOR = (
    "math/g0_cycles/L372_area1_shell/doors/"
    "area_r_usable_depth_collapse"
)
ROUTE = (
    "math/spine_potential/L526_no_nontrivial_t_cycles/routes/"
    "one_defect_uck_rung"
)
L618_SIZE = (
    "math/g0_cycles/L618_depth_m_collapse_identity/evidence/"
    "size_law_135"
)
MUTANTS = {
    "none",
    "diverge-conductor",
    "corrupt-output",
    "qualify-l328",
    "promote-l618",
}


def checked_root(argument: str) -> Path:
    root = Path(argument).resolve()
    actual = Path(
        subprocess.check_output(
            ["git", "-C", str(root), "rev-parse", "--show-toplevel"],
            text=True,
        ).strip()
    ).resolve()
    if actual != root:
        raise ValueError(f"--root must be the Git toplevel: {root} != {actual}")
    return root


def extract_frozen(
    root: Path, destination: Path
) -> tuple[Path, Path, Path]:
    archive = subprocess.check_output(
        [
            "git",
            "-C",
            str(root),
            "archive",
            "--format=tar",
            PIN,
            DOOR,
            ROUTE,
            L618_SIZE,
        ]
    )
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as bundle:
        bundle.extractall(destination, filter="data")
    return destination / DOOR, destination / ROUTE, destination / L618_SIZE


def squash(text: str) -> str:
    return " ".join(text.split())


def markdown_section(text: str, start: str, end: str) -> str:
    try:
        body = text.split(start, 1)[1]
        return body.split(end, 1)[0]
    except IndexError as exc:
        raise ValueError(f"missing section boundary {start!r} / {end!r}") from exc


def mutate_pages(door: str, route: str, mutant: str) -> tuple[str, str]:
    if mutant == "diverge-conductor":
        old = "D(C) plays D_{j−1}"
        assert old in route
        route = route.replace(old, "D(C) plays D_{j−2}", 1)
    elif mutant == "qualify-l328":
        old_door = "close large parameters by L328"
        old_route = "L328 closes large parameters on both\nsides"
        assert old_door in door and old_route in route
        door = door.replace(
            old_door,
            "leave large-parameter closure as a posed L328 input",
            1,
        )
        route = route.replace(
            old_route,
            "large-parameter closure from L328 remains posed on both\nsides",
            1,
        )
    return door, route


def alignment_leg(door_text: str, route_text: str) -> tuple[bool, list[str]]:
    door = squash(markdown_section(door_text, "## Program", "## The bar"))
    route = squash(
        markdown_section(
            route_text,
            "**Door transport note (the owning front's cross-reading).**",
            "## Posed sub-problem",
        )
    )
    checks = {
        "auxiliary_conductor": (
            "circuit conductor D(C)" in door
            and "against D_{j−1}" in door
            and "D(C) plays D_{j−1}" in route
        ),
        "collapse_carrier": (
            "six-monomial collapse" in door
            and "six-monomial relation plays the depth continuant's collapse"
            in route
        ),
        "position_regime": (
            "regime-split the defect position" in door
            and "regime split over b0 plays the door's seam-spread frames" in route
        ),
        "l328_named_both": "L328" in door and "L328" in route,
        "no_subsumption_or_theorem_transport": (
            "Neither statement subsumes the other" in door
            and "does NOT transport as theorems" in route
        ),
        "navigation_no_mint": (
            "cross-reading is navigation, not a claim" in door
            and "Cross-reading only; no mint rides this note" in route
        ),
        "audit_debt": "audit debt" in door and "audit debt" in route,
    }
    return all(checks.values()), [
        *(f"{name}={value}" for name, value in checks.items()),
        "contradictory_aligned_anchor=none",
    ]


def carry_from_blocks(lengths: list[int], excesses: list[int]) -> int:
    """Block-identity evaluation, without constructing the exponent word."""
    K = sum(lengths)
    A = K + sum(excesses)
    total = 3**K - 2**A
    endpoint = 0
    prior_excess = 0
    for length, excess in zip(lengths, excesses):
        endpoint += length
        exponent = endpoint + prior_excess
        total += (
            2**exponent
            * (2**excess - 1)
            * 3 ** (K - endpoint)
        )
        prior_excess += excess
    return total


def cell_first_census() -> tuple[int, int, int]:
    """Reproduce the filed rectangular census in cell-first order.

    The author's direct scan loops over ``(m,k,h,kappa,eta,b0)`` and
    constructs words.  Here ``(K,A)`` are outermost; ``kappa`` and ``eta``
    are solved from the cell, and rho is evaluated by the block identity.
    """
    configurations = hits = 0
    cells: set[tuple[int, int]] = set()
    # These exact outer bounds are consequences of the filed parameter box.
    for K in range(2, 53):
        for A in range(K + 2, 105):
            Delta = 2**A - 3**K
            if Delta <= 0:
                continue
            for m in range(2, 9):
                for k in range(1, 7):
                    kp = K - (m - 1) * k
                    if kp < 1 or abs(kp - k) > 4:
                        continue
                    for h in range(1, 7):
                        hp = A - K - (m - 1) * h
                        if (
                            hp < 1
                            or abs(hp - h) > 4
                            or (kp, hp) == (k, h)
                        ):
                            continue
                        for b0 in range(1, m + 1):
                            lengths = [
                                kp if block == b0 else k
                                for block in range(1, m + 1)
                            ]
                            excesses = [
                                hp if block == b0 else h
                                for block in range(1, m + 1)
                            ]
                            carry = carry_from_blocks(lengths, excesses)
                            configurations += 1
                            cells.add((K, A))
                            hits += int(carry % Delta == 0)
    return configurations, len(cells), hits


def reproduction_leg(
    route_dir: Path, mutant: str
) -> tuple[bool, list[str]]:
    expected_main = (route_dir / "evidence/output/results.json").read_bytes()
    expected_direct = (
        route_dir / "evidence/parameter_bounded_scan/direct_scan.json"
    ).read_bytes()
    expected_stdout = (
        route_dir / "evidence/parameter_bounded_scan/direct_scan.stdout"
    ).read_text()
    if mutant == "corrupt-output":
        parsed = json.loads(expected_main)
        parsed["six_monomial_configurations"] -= 1
        expected_main = (
            json.dumps(parsed, indent=2, sort_keys=True) + "\n"
        ).encode()

    main = subprocess.run(
        [sys.executable, str(route_dir / "evidence/main.py")],
        cwd=route_dir / "evidence",
        text=True,
        capture_output=True,
        timeout=60,
        check=False,
    )
    regenerated_main = (route_dir / "evidence/output/results.json").read_bytes()
    with tempfile.TemporaryDirectory(prefix="uck-direct-") as out_dir:
        regenerated_direct = Path(out_dir) / "direct.json"
        direct = subprocess.run(
            [
                sys.executable,
                str(
                    route_dir
                    / "evidence/parameter_bounded_scan/direct_scan.py"
                ),
                "--baseline-m-max",
                "8",
                "--baseline-k-max",
                "6",
                "--baseline-h-max",
                "6",
                "--baseline-defect-max",
                "4",
                "--infinite-witness-h-max",
                "100",
                "--output",
                str(regenerated_direct),
            ],
            text=True,
            capture_output=True,
            timeout=60,
            check=False,
        )
        regenerated_direct_bytes = regenerated_direct.read_bytes()

    cell_count, cell_total, cell_hits = cell_first_census()
    checks = {
        "main_exit": main.returncode == 0,
        "main_nine_pass_rows": main.stdout.count("PASS ") == 9,
        "main_output_identical": regenerated_main == expected_main,
        "direct_exit": direct.returncode == 0,
        "direct_output_identical": regenerated_direct_bytes == expected_direct,
        "direct_stdout_identical": direct.stdout == expected_stdout,
        "cell_first_count": cell_count == 52_921,
        "cell_first_hits": cell_hits == 0,
    }
    return all(checks.values()), [
        *(f"{name}={value}" for name, value in checks.items()),
        f"cell_first_cells={cell_total}",
        f"cell_first_configurations={cell_count}",
        f"cell_first_hits={cell_hits}",
    ]


def support_leg(
    door_text: str,
    route_text: str,
    route_dir: Path,
    l618_size_dir: Path,
) -> tuple[bool, list[str]]:
    door = squash(markdown_section(door_text, "## Program", "## The bar"))
    door_all = squash(door_text)
    route_note = squash(
        markdown_section(
            route_text,
            "**Door transport note (the owning front's cross-reading).**",
            "## Posed sub-problem",
        )
    )
    route_all = squash(route_text)
    engine = (route_dir / "evidence/main.py").read_text()
    manifest_names = [
        line.split(maxsplit=1)[1]
        for line in (l618_size_dir / "SHA256SUMS.txt").read_text().splitlines()
        if line.strip()
    ]
    missing_manifest_files = sorted(
        name for name in manifest_names if not (l618_size_dir / name).is_file()
    )
    checks = {
        "present_tense_closure_sentence": (
            "close large parameters by L328" in door
            and "L328 closes large parameters on both sides" in route_note
        ),
        "uck_predicates_admitted_missing": (
            "five battery steps carry no exact predicates in this entry yet"
            in route_all
        ),
        "door_l328_only_avenue_admitted_insufficient": (
            "L328-plus-any-finite-prefix avenue is proved insufficient in principle"
            in door_all
        ),
        "uck_engine_has_no_l328_leg": "L328" not in engine and "Rhin" not in engine,
        "cited_size_law_manifest_has_three_missing_files": (
            missing_manifest_files
            == ["SUMMARY.md", "run.stderr", "run.stdout"]
        ),
        "gmpy2_dependency_has_no_local_pin": (
            "import gmpy2" in (l618_size_dir / "probe.py").read_text()
            and not any(
                (l618_size_dir / name).exists()
                for name in (
                    "requirements.txt",
                    "requirements.lock",
                    "pyproject.toml",
                )
            )
        ),
    }
    # Passing means the exact unsupported-claim witness was reproduced.
    return all(checks.values()), [
        *(f"{name}={value}" for name, value in checks.items()),
        f"missing_manifest_files={missing_manifest_files}",
        "finding=present-tense L328 closure is not established by the committed probe",
    ]


def ledger_rows(root: Path) -> dict[str, tuple[str, str]]:
    ledger = subprocess.check_output(
        [
            "git",
            "-C",
            str(root),
            "show",
            f"{FILING_LEDGER_COMMIT}:math/lemmas.md",
        ],
        text=True,
    )
    wanted = {"L328", "L337", "L372", "L618"}
    rows: dict[str, tuple[str, str]] = {}
    for line in ledger.splitlines():
        if not line.startswith("| L"):
            continue
        # Split only Markdown column separators.  Statements themselves use
        # escaped ``\|`` for absolute values, so splitting on every pipe is
        # wrong.
        fields = line.strip().split(" | ")
        claim_id = fields[0].removeprefix("| ").strip()
        if claim_id in wanted:
            rows[claim_id] = (fields[-4].strip(), fields[-3].strip())
    return rows


def dependency_leg(
    root: Path, door_text: str, route_text: str, mutant: str
) -> tuple[bool, list[str]]:
    rows = ledger_rows(root)
    if mutant == "promote-l618":
        rows["L618"] = (rows["L618"][0], "1")
    door = squash(markdown_section(door_text, "## Program", "## The bar"))
    route = squash(
        markdown_section(
            route_text,
            "**Door transport note (the owning front's cross-reading).**",
            "## Posed sub-problem",
        )
    )
    l328_ok = rows["L328"] == ("proved", "1")
    l618_cited = (
        "identity package is" in door
        and "L618" in door
        and "L618's size law" in route
    )
    strict_failure = rows["L618"] == ("proved", "0") and l618_cited
    passed = l328_ok and strict_failure
    return passed, [
        f"filing_ledger_commit={FILING_LEDGER_COMMIT}",
        f"L328={rows['L328']}",
        f"L337={rows['L337']}",
        f"L372={rows['L372']}",
        f"L618={rows['L618']}",
        f"L618_explicitly_cited={l618_cited}",
        "strict_reading=fails_part_e_on_L618_tier0",
        "navigation_reading=no_proof_premise; commissioner_classifies",
    ]


def print_leg(name: str, passed: bool, details: list[str]) -> None:
    print(f"{'PASS' if passed else 'FAIL'} LEG {name}")
    for detail in details:
        print(f"  {detail}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True)
    parser.add_argument("--mutant", default="none", choices=sorted(MUTANTS))
    args = parser.parse_args()
    root = checked_root(args.root)

    with tempfile.TemporaryDirectory(prefix="uck-cross-reading-") as temp:
        door_dir, route_dir, l618_size_dir = extract_frozen(root, Path(temp))
        door_text = (door_dir / "_index.md").read_text()
        route_text = (route_dir / "_index.md").read_text()
        door_text, route_text = mutate_pages(
            door_text, route_text, args.mutant
        )
        legs = [
            ("cross_reading_alignment", *alignment_leg(door_text, route_text)),
            (
                "evidence_and_cell_first_reproduction",
                *reproduction_leg(route_dir, args.mutant),
            ),
            (
                "unsupported_l328_closure_surface",
                *support_leg(
                    door_text, route_text, route_dir, l618_size_dir
                ),
            ),
            (
                "filing_time_dependency_discipline",
                *dependency_leg(
                    root, door_text, route_text, args.mutant
                ),
            ),
        ]

    for name, passed, details in legs:
        print_leg(name, passed, details)
    all_pass = all(passed for _, passed, _ in legs)
    print(
        "AUDIT_OUTCOME="
        + ("REFUTED_AS_STATED" if all_pass else "CONTROL_OR_AUDIT_FAILURE")
    )
    print("VERDICT=" + ("PASS" if all_pass else "FAIL"))
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
