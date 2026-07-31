#!/usr/bin/env python3
"""Static/rerun fidelity checks for the frozen lot-3 claim surface."""

from __future__ import annotations

import argparse
from pathlib import Path


PIN = "95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d"


def require_all(text: str, carriers: tuple[str, ...], label: str) -> None:
    for carrier in carriers:
        if carrier not in text:
            raise AssertionError(f"{label} carrier missing: {carrier!r}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--author-output", required=True, type=Path)
    parser.add_argument("--mutate-expected-count", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    if (root / ".frozen-pin").read_text().strip() != PIN:
        raise AssertionError("wrong frozen pin")
    base = (
        root
        / "math/spine_potential/L526_no_nontrivial_t_cycles/doors/"
        "corner_window"
    )
    page = (base / "signed_residual_carry.md").read_text()
    evidence = (base / "evidence/signed_residual_carry/_index.md").read_text()
    door = (base / "_index.md").read_text()
    output = args.author_output.read_text()

    require_all(
        page,
        (
            "**Exact lift.**",
            "**Two-branch dynamics.**",
            "**Exact tail language.**",
            "the union being **disjoint**",
            "**Block event map.**",
            "**Corner anchor.**",
            "**The floor is internal to the language.**",
            "**The admissible lattice loses nothing.**",
            "makes the *demand*",
            "membership are NOT\nsign-consuming",
            "Candidate proof awaiting adversarial",
            "No verification tier is asserted",
        ),
        "page",
    )
    require_all(
        evidence,
        (
            "length 12",
            "51,870 real orbit prefix states",
            "47 closed orbits",
            "15 twin cycle representatives",
            "Decimal 300/500",
            '"INDEPENDENT RECHECK PASS: 0 failures" (21 checks)',
        ),
        "evidence index",
    )
    require_all(
        door,
        (
            "signed_residual_carry",
            "disjoint two-branch grammar and binomial cardinality",
            "1 < H_0 = (x+1)/T < 2",
            "Candidate proof awaiting adversarial",
        ),
        "door index",
    )

    expected = 22 if args.mutate_expected_count else 21
    pass_rows = sum(line.startswith("PASS  ") for line in output.splitlines())
    if pass_rows != expected:
        raise AssertionError(f"author PASS rows={pass_rows}, expected={expected}")
    require_all(
        output,
        (
            "51870 prefix states",
            "all cells to length 12  91 cells",
            "8191 budgets total",
            "47 closed orbits",
            "15 representatives",
            "15/15",
            "prec 300: floor(T)=11235001691093021257301",
            "prec 500: floor(T)=11235001691093021257301",
            "INDEPENDENT RECHECK PASS: 0 failures",
        ),
        "author rerun",
    )
    print(
        "PASS restatement_and_rerun_fidelity "
        "five statement clauses, two supplied facts, sign-site fence, rung label, "
        "door summary, and all quoted 21-row output carriers match the frozen bytes"
    )


if __name__ == "__main__":
    main()
