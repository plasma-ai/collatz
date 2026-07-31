#!/usr/bin/env python3
"""Disjoint symbolic reproduction of the L612 density-scale kill.

The audited steward's witness also checks anchor dynamics, bridge identities,
rank, and window enumerations.  This leg does none of those things.  It reads
the frozen card, follows only the card's displayed epsilon definitions, and
compares the exact integer exponents symbolically.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from fractions import Fraction
from pathlib import Path


PIN = "837cce4d04f7ea8f7e5a7578a0c5de1de2d27382"
CARD_PATH = "math/g1_tower/L612_low_low_hop_census/_index.md"
LEDGER_PATH = "math/lemmas.md"
REPORT_COMMIT = "dfa411bbf2a5ae13bad82c7703b404aca5d49271"
REPORT_PATH = ".fractal/main.collatz.g1.verify_supply_package/REPORT.md"


def check(name: str, condition: bool, detail: str) -> bool:
    print(f"{'PASS' if condition else 'FAIL'} {name}: {detail}")
    return condition


def ceil_fraction(value: Fraction) -> int:
    return (value.numerator + value.denominator - 1) // value.denominator


def frozen_card(repo: Path) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), "show", f"{PIN}:{CARD_PATH}"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return result.stdout.decode("utf-8")


def committed_text(repo: Path, rev: str, path: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), "show", f"{rev}:{path}"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return result.stdout.decode("utf-8")


def tier_of(ledger: str, claim_id: str) -> tuple[str, str, str]:
    line = next(
        row for row in ledger.splitlines() if row.startswith(f"| {claim_id} |")
    )
    tail = [cell.strip() for cell in line.strip().strip("|").rsplit("|", 5)]
    _statement, _area, status, tier, standing, _link = tail
    return status, tier, standing


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument(
        "--mutation",
        choices=("none", "repair-scale", "promote-dependencies"),
        default="none",
        help=(
            "repair the advertised scale, or make both load-bearing "
            "dependencies pass"
        ),
    )
    args = parser.parse_args()

    card = frozen_card(args.repo.resolve())
    ledger = committed_text(args.repo.resolve(), PIN, LEDGER_PATH)
    steward_report = committed_text(
        args.repo.resolve(), REPORT_COMMIT, REPORT_PATH
    )
    normalized = " ".join(card.split())
    epsilon = Fraction(1, 1)
    k_epsilon = ceil_fraction(Fraction(2, 1) / epsilon)
    included_widths = tuple(range(1, k_epsilon + 1))
    e1 = 4 * 18**9
    e2 = 6 * 30**15
    advertised_log = e2 if args.mutation == "repair-scale" else e1
    l580 = tier_of(ledger, "L580")
    l611 = tier_of(ledger, "L611")
    report_l611_start = steward_report.index("## L611 Verdict")
    report_l612_start = steward_report.index("## L612 (a) Restatement")
    l611_batch_failed = (
        "**refuted-as-stated**"
        in steward_report[report_l611_start:report_l612_start]
    )
    if args.mutation == "promote-dependencies":
        l580 = ("proved", "1", "")
        l611 = ("proved", "1", "")
        l611_batch_failed = False

    results = [
        check("frozen_card_loaded", "id: L612" in card, f"pin={PIN}"),
        check(
            "displayed_epsilon_domain",
            "0 < epsilon <= 1" in card,
            "largest allowed epsilon is exactly 1",
        ),
        check(
            "displayed_K_formula",
            "K_epsilon = ceil(2/epsilon)" in card,
            f"epsilon=1 gives K_epsilon={k_epsilon}",
        ),
        check(
            "displayed_C_formula",
            "C_M(K) = q_M^2 * sum_{W=1}^K B_W" in card,
            f"included widths={included_widths}",
        ),
        check(
            "card_advertises_B1_scale",
            (
                "793437161472" in card
                and "density display first bites" in normalized
                and advertised_log == e1
            ),
            f"advertised_log={advertised_log}",
        ),
        check(
            "exact_exponents",
            e1 == 793_437_161_472
            and e2 == 86_093_442_000_000_000_000_000,
            f"log_B1={e1}, log_B2={e2}",
        ),
        check(
            "displayed_modulus_scale_contradiction",
            k_epsilon == 2 and included_widths == (1, 2) and e2 > advertised_log,
            (
                "q_M>=1, so C_M(2)>exp(log_B2) and "
                f"N_1>2*exp({e2}); advertised_log={advertised_log}"
            ),
        ),
        check(
            "declared_dependencies",
            "depends_on: [L29, L379, L580, L611]" in card,
            "L580 and L611 are load-bearing declared premises",
        ),
        check(
            "dependency_contract_failure",
            (
                l580 == ("proved", "0", "")
                and l611 == ("proved", "0", "")
                and l611_batch_failed
            ),
            (
                f"L580={l580}, L611={l611}, "
                f"L611_batch_failed={l611_batch_failed}"
            ),
        ),
    ]

    print(f"python={sys.version.split()[0]}")
    print("arithmetic=exact integers and fractions.Fraction; exp never evaluated")
    print(
        "route=frozen-formula and ledger/report parsing; "
        "no orbit or window enumeration"
    )
    print(f"checks={sum(results)}/{len(results)}")
    passed = all(results)
    print(f"RESULT {'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
