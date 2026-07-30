#!/usr/bin/env python3
"""Literal audit of the three target surfaces in an extracted pinned archive.

This script never imports or executes author code.  It reads the bytes produced
by ``git archive`` and checks that the report's decisive textual findings are
actually present.  ``--inject-fault`` changes one expected literal and must
fail.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


class Checks:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, label: str, condition: bool, detail: str = "") -> None:
        status = "PASS" if condition else "FAIL"
        suffix = f" [{detail}]" if detail else ""
        print(f"{status} {label}{suffix}")
        if not condition:
            self.failures.append(label)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def source_text(directory: Path) -> str:
    return "\n".join(read(path) for path in sorted(directory.glob("*.py")))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive-root", type=Path, required=True)
    parser.add_argument(
        "--inject-fault",
        action="store_true",
        help="expect the nonexistent phrase 'eight of nine'; must fail",
    )
    args = parser.parse_args()
    root = args.archive_root
    checks = Checks()

    a_home = root / (
        "math/g2_divergence/L419_coset_minimum_reduction/routes/"
        "transport_window_induction"
    )
    b_home = root / (
        "math/spine_potential/L315_reaching_one_iff_kills/leads/"
        "barrier_unification"
    )
    c_home = root / (
        "math/g2_divergence/L568_coset_minimum_reduction/leads/"
        "ladder_step_closure"
    )
    a_page = read(a_home / "_index.md")
    b_page = read(b_home / "_index.md")
    c_page = read(c_home / "_index.md")
    a_code = source_text(a_home / "evidence")
    b_code = source_text(b_home / "evidence")
    c_code = source_text(c_home / "evidence")

    expected_reach = "For eight of the nine" if args.inject_fault else "For seven of the nine"
    checks.check(
        "surface B contains the seven-empty-codomain sentence",
        expected_reach in b_page and "empty codomain" in b_page,
        f"expected={expected_reach!r}",
    )
    checks.check(
        "surface B also contains the five-row classification",
        "five method-shape unavailability results" in b_page
        and "**C** — class emptiness / false conclusion" in b_page
        and "**L26/L27, L38/L62, L167, L175, L19**" in b_page,
    )
    checks.check(
        "surface B's added L5/L118 candidate domains are visibly inhabited",
        "equal real `x_j` solving the identity exactly" in b_page
        and "every pattern realized at every scale" in b_page,
    )
    checks.check(
        "surface B no-float reproduction note is contradicted by source",
        "all exact-integer, no floats" in b_code and "span**0.5" in b_code,
    )

    checks.check(
        "surface A states the unscoped 36-cell consequence",
        "Beta-indexed re-entry exists (36 cells at 2 of" in a_page,
    )
    checks.check(
        "surface A evidence has no 36-cell test",
        "36" not in a_code and "one-sided predecessor representation" not in a_code,
    )
    checks.check(
        "surface A claims an order-minimality check absent from its evidence",
        "established by the order-minimality" in a_page
        and "order-minimality" not in a_code
        and "cofactor" not in a_code,
    )

    other_c1_moduli = ("601", "961", "8719", "5953", "5167", "42937")
    checks.check(
        "surface C claims main.py covers C1/C2",
        "the C1/C2 refutation witnesses" in c_page,
    )
    checks.check(
        "surface C main.py checks only the explicit 2593/6791 C2 pair",
        "2593" in c_code
        and "6791" in c_code
        and not any(modulus in read(c_home / "evidence/main.py") for modulus in other_c1_moduli),
    )
    phase_literals = (
        "9365962583",
        "1507584097278761",
        "1146192361748037144726",
    )
    checks.check(
        "surface C claims prime/order-minimality evidence absent from source",
        "orders are checked for minimality" in c_page
        and not any(literal in c_code for literal in phase_literals)
        and "is_prime" not in c_code
        and "cofactor" not in c_code,
    )

    if checks.failures:
        print(f"\nFROZEN SURFACE AUDIT FAILED: {len(checks.failures)}")
        return 1
    print("\nFROZEN SURFACE AUDIT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
