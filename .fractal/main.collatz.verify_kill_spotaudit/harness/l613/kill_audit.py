#!/usr/bin/env python3
"""Disjoint exact reproduction of the L613 price-clause kill.

The audited steward's witness constructs finite Eulerian words and samples
anchor dynamics.  This leg does neither.  It parses the frozen statement and
uses only integer parity to solve

    2 * ceil(sqrt(N / B_1)) - 1 > M

exactly.  It separately parses the pinned claim ledger and the order of the
three verdicts in the audited steward report.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from fractions import Fraction
from pathlib import Path


PIN = "837cce4d04f7ea8f7e5a7578a0c5de1de2d27382"
CARD_PATH = "math/g1_tower/L613_pair_uniform_census_rate/_index.md"
PROOF_PATH = "math/g1_tower/L613_pair_uniform_census_rate/_proof.md"
LEDGER_PATH = "math/lemmas.md"
REPORT_COMMIT = "dfa411bbf2a5ae13bad82c7703b404aca5d49271"
REPORT_PATH = ".fractal/main.collatz.g1.verify_supply_package/REPORT.md"


def check(name: str, condition: bool, detail: str) -> bool:
    print(f"{'PASS' if condition else 'FAIL'} {name}: {detail}")
    return condition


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


def verdict_between(report: str, start: str, end: str) -> bool:
    lo = report.index(start)
    hi = report.index(end, lo + len(start))
    return "**refuted-as-stated**" in report[lo:hi]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument(
        "--mutation",
        choices=("none", "repair-even-threshold", "promote-dependencies"),
        default="none",
        help=(
            "replace the even-M advertised threshold by the exact one, "
            "or repair all load-bearing dependency inputs"
        ),
    )
    args = parser.parse_args()
    repo = args.repo.resolve()

    card = committed_text(repo, PIN, CARD_PATH)
    proof = committed_text(repo, PIN, PROOF_PATH)
    ledger = committed_text(repo, PIN, LEDGER_PATH)
    steward_report = committed_text(repo, REPORT_COMMIT, REPORT_PATH)
    normalized_card = " ".join(card.split())
    normalized_proof = " ".join(proof.split())

    # For M=2h, q=ceil(sqrt(x)) makes 2q-1>M exactly when x>h^2.
    # The frozen price instead advertises x >= ((M+1)/2)^2.
    m = 1000
    h = m // 2
    exact_lower_square = Fraction(h * h, 1)
    frozen_square = Fraction((m + 1) ** 2, 4)
    advertised_square = (
        exact_lower_square
        if args.mutation == "repair-even-threshold"
        else frozen_square
    )
    gap = advertised_square - exact_lower_square
    inventory = (3, 31, 10**3, 10**6, 10**12)
    even_inventory = tuple(value for value in inventory if value % 2 == 0)

    l580 = tier_of(ledger, "L580")
    l611 = tier_of(ledger, "L611")
    l612 = tier_of(ledger, "L612")
    l611_failed = verdict_between(
        steward_report, "## L611 Verdict", "## L612 (a) Restatement"
    )
    l612_failed = verdict_between(
        steward_report, "## L612 Verdict", "## L613 (a) Restatement"
    )
    if args.mutation == "promote-dependencies":
        l580 = ("proved", "1", "")
        l611 = ("proved", "1", "")
        l612 = ("proved", "1", "")
        l611_failed = False
        l612_failed = False

    results = [
        check("frozen_card_loaded", "id: L613" in card, f"pin={PIN}"),
        check(
            "map_and_clock_fence",
            (
                "positive shortcut-`T` anchor coordinates" in normalized_card
                and "indexing anchors in all-anchor order" in normalized_card
                and "[map: T]" in card
            ),
            "positive shortcut T; all-anchor index; no C/Syracuse clock",
        ),
        check(
            "killed_card_clause_present",
            (
                "forces a mantissa exceeding `M` only once" in normalized_card
                and "2*log_2((M+1)/2)" in card
            ),
            "card says only once at the displayed ((M+1)/2)^2 threshold",
        ),
        check(
            "proof_clause_present",
            (
                "forces a mantissa exceeding \\(M\\) as soon as" in normalized_proof
                and "\\log_2\\frac{M+1}{2}" in proof
            ),
            "proof repeats the threshold as an i.e./as-soon-as equivalence",
        ),
        check(
            "even_M_is_in_inventory",
            even_inventory == (1000, 1_000_000, 1_000_000_000_000),
            f"even_inventory={even_inventory}",
        ),
        check(
            "exact_even_threshold",
            exact_lower_square == 250_000,
            (
                f"M={m}, h={h}; the record lower bound exceeds M "
                f"exactly when N/B1>{exact_lower_square}"
            ),
        ),
        check(
            "advertised_even_threshold_overstates",
            advertised_square > exact_lower_square,
            (
                f"actual_square={exact_lower_square}; "
                f"advertised_square={advertised_square}"
            ),
        ),
        check(
            "counterexample_interval_width_gt_one",
            gap > 1,
            (
                f"scaled gap={gap}; absolute interval width=B1*{gap}>1, "
                "so an integer N lies strictly between the thresholds"
            ),
        ),
        check(
            "declared_dependencies",
            "depends_on: [L29, L379, L580, L611, L612]" in card,
            "L580, L611, and L612 are declared load-bearing inputs",
        ),
        check(
            "dependency_contract_failure",
            (
                l580 == ("proved", "0", "")
                and l611 == ("proved", "0", "")
                and l612 == ("proved", "0", "")
                and l611_failed
                and l612_failed
            ),
            (
                f"L580={l580}, L611={l611}, L612={l612}, "
                f"L611_failed={l611_failed}, L612_failed={l612_failed}"
            ),
        ),
    ]

    print(f"python={sys.version.split()[0]}")
    print("arithmetic=exact integers and fractions.Fraction; B1 never evaluated")
    print(
        "route=parity threshold plus frozen ledger/report parsing; "
        "no orbit, word, Eulerian, or window enumeration"
    )
    print(f"checks={sum(results)}/{len(results)}")
    passed = all(results)
    print(f"RESULT {'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
