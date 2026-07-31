#!/usr/bin/env python3
"""Digest-authenticated STEPCL carrier and evidence-scope census.

The leg examines the complete six-file frozen lead tree.  It does not infer
mathematics from an author's summary: it distinguishes a theorem carrier on the
claim page from a finite checker for a sibling package, and compares the lead's
explicit continued-spine verification count with every executable source that
could carry it.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import re
from math import gcd
from pathlib import Path


REL = Path("math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure")
EXPECTED = {
    "_index.md",
    "evidence/_index.md",
    "evidence/main.py",
    "evidence/phase_orders.py",
    "evidence/prune_census.json",
    "evidence/prune_census.py",
}
PAGE_SHA = "0a543e28d630ca4f0a3a473627ade149a9fdc244ce311a4f42134c046a52aaee"
MAIN_SHA = "6a1849e252fc859ba822c9862a2ad2fd6e61bd5ed8e4de1cd68df1c8a4b44a43"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def literal_assignment(source: str, name: str):
    tree = ast.parse(source)
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == name:
                    return ast.literal_eval(node.value)
    raise AssertionError(f"assignment {name} not found")


def main_shift_modes(spine: tuple[tuple[int, int], ...]) -> dict[str, int]:
    e = lambda w: 2 ** w[0] - 3 ** w[1]
    det = lambda x, y: x[0] * y[1] - x[1] * y[0]
    counts = {"turn": 0, "straight": 0}
    for k in range(2, len(spine)):
        rpp, rp, cur = spine[k - 2], spine[k - 1], spine[k]
        dpp, dp = abs(e(rpp)), abs(e(rp))
        if dp <= 1 or dpp <= 1 or gcd(e(rpp), dp) != 1:
            continue
        u = (cur[0] - rp[0], cur[1] - rp[1])
        if abs(det(rp, rpp)) != 1 or abs(det(rp, u)) != 1:
            continue
        mode = "turn" if det(rp, rpp) != det(rp, u) else "straight"
        counts[mode] += 1
    return counts


def has_transport_theorem_carrier(page: str) -> bool:
    lower = page.lower()
    return all(
        marker in lower
        for marker in (
            "rung-transfer lemma",
            "canonical range",
            "exact drift",
            "asymmetric bounds",
        )
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact-root", type=Path, required=True)
    parser.add_argument(
        "--control",
        choices=("none", "inject_transport", "repair_shift_scope"),
        default="none",
        help="in-memory repair controls; either must make the expected-finding leg fail",
    )
    args = parser.parse_args()
    root = args.artifact_root / REL
    page_path = root / "_index.md"
    evidence = root / "evidence"
    main_path = evidence / "main.py"

    inventory = {
        str(path.relative_to(root)) for path in root.rglob("*") if path.is_file()
    }
    if inventory != EXPECTED:
        print(f"FAIL inventory expected={sorted(EXPECTED)} actual={sorted(inventory)}")
        return 1
    if sha256(page_path) != PAGE_SHA or sha256(main_path) != MAIN_SHA:
        print(
            "FAIL digest "
            f"page={sha256(page_path)} main={sha256(main_path)}"
        )
        return 1

    page = page_path.read_text(encoding="utf-8")
    evidence_card = (evidence / "_index.md").read_text(encoding="utf-8")
    main_source = main_path.read_text(encoding="utf-8")
    if args.control == "inject_transport":
        page += (
            "\n**Rung-transfer lemma.** For every beta the canonical range, exact "
            "drift, and asymmetric bounds hold by the displayed derivation.\n"
        )
    if args.control == "repair_shift_scope":
        page = re.sub(
            r"Verified exactly on 10\s+turns and 6 straight steps",
            "Verified exactly on 3 turns and 3 straight steps",
            page,
            flags=re.S,
        )

    carrier_missing = not has_transport_theorem_carrier(page)
    sibling_only = (
        "rung-transfer lemma's range/transport/drift/bound clauses" in evidence_card
        and "transport_window_induction" in evidence_card
        and "rung-transfer lemma" in main_source
    )

    spine = literal_assignment(main_source, "SPINE")
    counts = main_shift_modes(spine)
    match = re.search(
        r"Verified exactly on\s+(\d+)\s+turns and\s+(\d+)\s+straight steps",
        page,
        flags=re.S,
    )
    if match is None:
        print("FAIL continued-spine verification sentence missing")
        return 1
    claimed = {"turn": int(match.group(1)), "straight": int(match.group(2))}
    python_sources = {
        path.name: path.read_text(encoding="utf-8") for path in evidence.glob("*.py")
    }
    shift_carriers = sorted(
        name for name, source in python_sources.items() if "closed-form transport shift" in source
    )
    scope_mismatch = claimed != counts and shift_carriers == ["main.py"]

    loose = sorted(
        path.name
        for path in evidence.iterdir()
        if path.is_file() and path.name not in {"_index.md", "main.py"}
    )
    universal_sample_label = (
        "x lies in +/-<2,3> at every fan step" in main_source
        and "for AA in range(2, 13)" in main_source
        and "for n in list(range(-3, 5))" in main_source
    )

    print(f"PASS inventory={len(inventory)} page_sha={PAGE_SHA} main_sha={MAIN_SHA}")
    print(
        f"FACT transport_carrier_missing={carrier_missing} "
        f"sibling_evidence_reference={sibling_only}"
    )
    print(
        f"FACT shift_page_claim={claimed} main_fixed_spine={counts} "
        f"shift_carriers={shift_carriers} mismatch={scope_mismatch}"
    )
    print(
        f"FACT universal_sample_label={universal_sample_label} "
        f"loose_evidence_files={loose}"
    )

    expected_findings = (
        carrier_missing
        and sibling_only
        and scope_mismatch
        and universal_sample_label
        and loose == ["phase_orders.py", "prune_census.json", "prune_census.py"]
    )
    if not expected_findings:
        print("RESULT=FAIL expected frozen-package finding no longer holds")
        return 1
    print("RESULT=PASS frozen carrier/scope findings reproduced")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
