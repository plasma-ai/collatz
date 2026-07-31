#!/usr/bin/env python3
"""Audit frozen-page labels, scope carriers, citations, and quoted counts."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from exact_common import DEMAND_REL, DOOR_REL, EVIDENCE_REL, PIN


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--generated", required=True, type=Path)
    parser.add_argument("--mutate-expected-levels", action="store_true")
    args = parser.parse_args()

    if (args.root / ".frozen-pin").read_text().strip() != PIN:
        raise AssertionError("frozen extraction pin mismatch")
    page = (args.root / DEMAND_REL).read_text()
    door_index = (args.root / DOOR_REL / "_index.md").read_text()
    evidence_index = (args.root / DOOR_REL / "evidence/_index.md").read_text()
    payload = json.loads(args.generated.read_text())

    required = (
        "candidate proof awaiting adversarial audit",
        "DE_b(J)&:\\Longleftrightarrow",
        "DE_{\\rm sel}(J)&:\\Longleftrightarrow",
        "Likewise \\(DE_b(J)\\) is obtained by dropping CP",
        "This draft does not independently re-prove the tier-0 selector theorem",
        "The asymptotic clauses for",
    )
    for text in required:
        if text not in page:
            raise AssertionError(f"scope or ladder-label carrier missing: {text!r}")
    if "DE_sel(J) iff the conjunction" not in door_index:
        raise AssertionError("door index no longer scopes the conjunction to DE_sel")
    if "independent_audit.py (second implementation over the" not in evidence_index:
        raise AssertionError("second-implementation label moved")
    if "Every planted control must exit nonzero" not in evidence_index:
        raise AssertionError("author-control contract moved")

    # As-stated finding: the title says the three-clause theorem is for DE(b),
    # but the definitions and theorem give it to DE_sel and explicitly drop CP
    # from DE_b.
    title_body_conflict = (
        "title: The corrected demand-set theorem for DE(b): HR, WR, CP exactly"
        in page
        and "DE_b(J)&:\\Longleftrightarrow" in page
        and "DE_{\\rm sel}(J)&:\\Longleftrightarrow" in page
        and "obtained by dropping CP" in page
    )
    if not title_body_conflict:
        raise AssertionError("expected title/body nomenclature conflict disappeared")

    # The page promises an exact witness in a named file.  Search the entire
    # extracted commit, not merely this door.
    citation = "average_failure_and_correction.md"
    targets = [
        path
        for path in args.root.rglob("*")
        if path.is_file()
        and (
            "average_failure" in path.name.lower()
            or "failure_and_correction" in path.name.lower()
        )
    ]
    if citation not in page or targets:
        raise AssertionError(
            f"dangling-citation finding changed: reference={citation in page}, "
            f"targets={targets}"
        )

    finite = payload["finite_demand_certificate"]
    expected_levels = 109 if args.mutate_expected_levels else 110
    checks = {
        "levels": (finite["levels"], expected_levels),
        "cond3": (finite["cond3_failing_levels"], 68),
        "max_d": (finite["max_chosen_determinant"], 667),
        "direct": (len(finite["direct_gcd_cross_checks"]), 6),
        "undecided_W": (len(finite["undecided_W"]), 0),
        "undecided_Cond3": (len(finite["undecided_Cond3"]), 0),
    }
    wrong = {key: pair for key, pair in checks.items() if pair[0] != pair[1]}
    if wrong:
        raise AssertionError(f"quoted carrier mismatch: {wrong}")
    ratio = finite["minimum_last_activation_G_ratio"]
    if (ratio["numerator"], ratio["denominator"], ratio["j"], ratio["r"]) != (
        "665", "8", 8, 6
    ):
        raise AssertionError(f"minimum G ratio moved: {ratio}")

    print(
        "FINDING title_body_nomenclature "
        "demand_set.md:3,25 versus :94-99,125-130"
    )
    print(
        "FINDING dangling_exact_witness_citation "
        "demand_set.md:42-44 target_missing_in_whole_frozen_tree"
    )
    print(
        "PASS quoted_carriers "
        "levels=110 cond3=68 undecided=0 max_d=667 direct=6 "
        "min_G=665/8@(6,8)"
    )
    print(
        "LABEL second_implementation is code-separated but shares the "
        "author's atanh enclosure route; it is not this verifier's disjoint leg"
    )


if __name__ == "__main__":
    main()
