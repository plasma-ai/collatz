#!/usr/bin/env python3
"""Frozen-page fidelity, label, citation, and consequence-surface audit."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from exact_common import DOOR_REL, PAGE_REL


def require(text: str, needle: str, label: str) -> None:
    if needle not in text:
        raise AssertionError(f"missing frozen carrier {label}: {needle!r}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument(
        "--control",
        choices=["wrong_standing", "missing_sign_fence"],
    )
    args = ap.parse_args()
    page_path = args.root / PAGE_REL
    page = page_path.read_text()
    door = (args.root / DOOR_REL / "_index.md").read_text()

    standing = (
        "**Standing:** author-recorded, tier 0. Results (A), (A'), (A''), (B), (C), (D)"
    )
    if args.control == "wrong_standing":
        standing = "**Standing:** independently verified"
    require(page, standing, "standing")
    sign = "Nothing here is a step\ntoward a cycle exclusion by itself"
    if args.control == "missing_sign_fence":
        sign = "This page proves a cycle exclusion"
    require(page, sign, "sign-scope fence")

    required = {
        "A exact": "HR(j)\\iff q_j>2^{t+2}. \\tag{A}",
        "A deficit": "r_j>j+1-\\log_2 q_j, \\tag{A''}",
        "B sufficient": "F_{j+1}>2^{t+2}\\ \\Longrightarrow\\ HR(j). \\tag{B}",
        "sharp list": "`j/h = 3.00000, 3.16000,\n3.22000, 3.24500, 3.25750`",
        "norm theorem": "lambda(M(w))  <=  (1+sqrt2)^a * phi^(t-a).",
        "sigma bracket": "`0.5296 < sigma* < 0.5297`",
        "order band": "`(t,a) = (18,10)` both behaviors occur",
        "false density consequence": "Above it, HR never fails",
        "position exactness": "the HR half of DE(b) is exactly",
    }
    for label, carrier in required.items():
        require(page, carrier, label)

    # Every wiki link target on this page must resolve in the frozen math tree.
    links = re.findall(r"\[\[([^|\]]+)(?:\|[^\]]+)?\]\]", page)
    missing: list[str] = []
    for target in links:
        candidate_page = args.root / "math" / f"{target}.md"
        candidate_index = args.root / "math" / target / "_index.md"
        if not candidate_page.exists() and not candidate_index.exists():
            missing.append(target)
    if missing:
        raise AssertionError(f"unresolved frozen wiki targets: {missing}")

    for engine in (
        "hr_geometric_gap.py",
        "norm_bound_check.py",
        "cp_witness_periods.py",
        "cond3_scope.py",
    ):
        if not (args.root / DOOR_REL / "evidence/depth_free" / engine).exists():
            raise AssertionError(f"missing advertised checker {engine}")

    require(
        door,
        "HR(j) ⟺ q_j·2^(r_j−1) > 2^j, so run position is one horn of a\n"
        "disjunction",
        "door disjunction correction",
    )

    print(
        "PASS restatement_fidelity standing=author-recorded_candidate "
        f"wiki_links={len(links)} missing=0 checkers=4 sign_scope=demand_only"
    )
    print(
        "FINDING internal_consequence_conflict "
        "page lines 289-292 say the norm bound is silent in the "
        "order-dependent (18,10) band, while lines 327-331 say density "
        "decides the binding clause and above the crossover HR never fails"
    )
    print(
        "FINDING crossover_definition "
        "lines 211-214 and 272-282 use an undefined 'some-survive crossover' "
        "and assert the open lower interval (sigma*,7/13]; under the natural "
        "infimum definition the norm and blocked-family asymptotics give "
        "equality at sigma*, not a strict lower bound"
    )
    print(
        "FINDING position_equivalence_overclaim "
        "lines 398-400 call HR exactly a pure large-digit-position condition, "
        "although (A'') is ladder-aware and (C)/(D) are one-way sufficient "
        "criteria; no reverse implication or checker row is supplied"
    )


if __name__ == "__main__":
    main()
