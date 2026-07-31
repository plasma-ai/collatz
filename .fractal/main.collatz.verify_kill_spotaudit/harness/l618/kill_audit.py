#!/usr/bin/env python3
"""Disjoint reproduction of the frozen L618 dependency-contract kill.

The steward's verifier reconstructs the continued-fraction ladder, evaluates
large Bohm--Sontacchi numerators, enumerates matchings, and runs exact gcd
checks before its surface test.  This leg does none of that mathematics.  It
independently joins three committed textual surfaces:

* the frozen L618 card and proof;
* the exact verdict-time generated ledger recorded in the steward report; and
* the committed steward report itself.

The resulting contradiction is purely contractual: the frozen proof expressly
uses L337(N2), while that premise is tier 0 in the verdict ledger.  The L372
frontmatter omission is checked separately and is not needed for the decisive
part-(e) failure.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


CLAIM_PIN = "cc80536bce517002b68f5ef7319a0ccdbaa940da"
CLAIM_PATH = "math/g0_cycles/L618_depth_m_collapse_identity"
VERDICT_LEDGER_PIN = "60088d0498436095d52b8cc1d1f74a6635444441"
REPORT_PIN = "42d65f4366d45736499f7c469a453643ab532b87"
REPORT_PATH = (
    "math/g0_cycles/L618_depth_m_collapse_identity/"
    "evidence/verify/report.md"
)


def committed_text(repo: Path, revision: str, path: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), "show", f"{revision}:{path}"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=60,
    )
    return result.stdout.decode("utf-8")


def ledger_status_tier(ledger: str, claim_id: str) -> tuple[str, str]:
    prefix = f"| {claim_id} |"
    rows = [line for line in ledger.splitlines() if line.startswith(prefix)]
    if len(rows) != 1:
        raise RuntimeError(
            f"expected exactly 1 row for {claim_id}, found {len(rows)}"
        )
    cells = [cell.strip() for cell in rows[0][2:-2].split(" | ")]
    return cells[3], cells[4]


def frontmatter_line(card: str, key: str) -> str:
    rows = [line for line in card.splitlines() if line.startswith(f"{key}:")]
    if len(rows) != 1:
        raise RuntimeError(f"expected exactly 1 {key} line, found {len(rows)}")
    return rows[0]


def check(name: str, condition: bool, detail: str) -> bool:
    print(f"{'PASS' if condition else 'FAIL'} {name}: {detail}")
    return condition


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument(
        "--mutation",
        choices=("none", "promote-l337", "remove-import"),
        default="none",
        help="repair the exact premise whose frozen/live join carries the kill",
    )
    args = parser.parse_args()
    repo = args.repo.resolve()

    card = committed_text(repo, CLAIM_PIN, f"{CLAIM_PATH}/_index.md")
    proof = committed_text(repo, CLAIM_PIN, f"{CLAIM_PATH}/_proof.md")
    ledger = committed_text(repo, VERDICT_LEDGER_PIN, "math/lemmas.md")
    report = committed_text(repo, REPORT_PIN, REPORT_PATH)
    normalized_report = " ".join(report.split())

    l337 = ledger_status_tier(ledger, "L337")
    l372 = ledger_status_tier(ledger, "L372")
    l375 = ledger_status_tier(ledger, "L375")
    if args.mutation == "promote-l337":
        l337 = ("proved", "1")

    import_phrase = "L337(N2) (tier 0 claim;"
    use_phrase = (
        "The adjacent Wronskian at level \\(r+1\\) — "
        "L337(N2)'s claim statement"
    )
    if args.mutation == "remove-import":
        proof = proof.replace(import_phrase, "self-contained N2 derivation;")
        proof = proof.replace(use_phrase, "The internally proved adjacent Wronskian")

    depends = frontmatter_line(card, "depends_on")
    explicit_import = import_phrase in proof and use_phrase in proof
    tier_zero_premise = l337 == ("proved", "0")
    dependency_failure = explicit_import and tier_zero_premise
    statement_uses_l372 = "L372(iii) Theorem CG's uniqueness" in card
    l372_omitted = statement_uses_l372 and "L372" not in depends

    results = [
        check(
            "frozen_card_and_pin",
            "id: L618" in card,
            f"pin={CLAIM_PIN}",
        ),
        check(
            "map_and_clock_fence",
            (
                "[map: exact (3x+1)/2^e steps]" in card
                and "for all 0 <= r < j" in card
                and "parity BEFORE" not in card
            ),
            "exact odd-step map; finite ladder-pair quantifier; no T-clock swap",
        ),
        check(
            "frozen_proof_imports_l337_n2",
            explicit_import,
            "adjacent Wronskian is introduced as L337(N2)'s claim statement",
        ),
        check(
            "verdict_ledger_tiers",
            (
                l337 == ("proved", "0")
                and l372 == ("proved", "1")
                and l375 == ("proved", "2")
            ),
            f"L337={l337}; L372={l372}; L375={l375}",
        ),
        check(
            "dependency_contract_failure",
            dependency_failure,
            f"explicit_import={int(explicit_import)}; L337_tier={l337[1]}",
        ),
        check(
            "l372_statement_use_omitted_from_frontmatter",
            l372_omitted,
            f"statement_use={int(statement_uses_l372)}; {depends}",
        ),
        check(
            "steward_characterization_matches",
            (
                "frozen proof nevertheless imports L337(N2) as its"
                in normalized_report
                and "load-bearing adjacent Wronskian" in normalized_report
                and "places L337 at tier 0" in normalized_report
                and "depends_on: [L337, L375]" in normalized_report
            ),
            "report names the same import, tier, and omitted-dependency line",
        ),
    ]

    print(f"python={sys.version.split()[0]}")
    print(
        "route=three-commit textual join; no continued fractions, rho, "
        "continuants, matchings, bit counts, or gcd computation"
    )
    print(f"checks={sum(results)}/{len(results)}")
    passed = all(results)
    print(f"RESULT {'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, subprocess.SubprocessError) as error:
        print(f"HARNESS ERROR: {error}", file=sys.stderr)
        raise SystemExit(2)
