#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Verdict-time parent-ledger dependency check for frozen L618.

The ledger read uses the exact parent revision recorded for Subject 4 in the
verification report. All statement/proof-site comparisons remain against the
frozen claim pin.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess

from common import (
    Audit,
    CLAIM,
    CheckFailure,
    PIN,
    git_bytes,
    git_text,
    ledger_row,
    sha256_bytes,
)


# Not rerun; the text of that date is not retained.
PARENT = "2026-07-30T13:44:31Z"
LEDGER = "math/lemmas.md"
L372_INDEX = "math/g0_cycles/L372_area1_shell/_index.md"
L372_PROOF = "math/g0_cycles/L372_area1_shell/_proof.md"
L375_INDEX = "math/g0_cycles/L375_c1_kernel/_index.md"
L375_PROOF = "math/g0_cycles/L375_c1_kernel/_proof.md"


def parent_tip(repo_root: Path) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo_root), "rev-parse", f"{PARENT}^{{commit}}"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=60,
    )
    return result.stdout.strip()


def dependency_predicate(
    index: str,
    rows: dict[str, list[str]],
    l372_index: str,
    l372_proof: str,
    l375_index: str,
    l375_proof: str,
) -> bool:
    l372 = rows["L372"]
    l375 = rows["L375"]
    declared_exactly = (
        index.count("depends_on: [L372, L375]") == 1
        and "depends_on: [L337" not in index
    )
    l372_clean = (
        l372[3] == "proved"
        and l372[4] == "1"
        and "stale" not in " ".join(l372).lower()
        and "unique nontrivial cross-level gcd through j = 16 is "
        "gcd(D_4, D_11) = 23" in l372[1]
        and "Theorem CG" in l372_index
        and "Through j = 16 the unique nontrivial cross-level" in l372_proof
        and "gcd is gcd(D_4, D_11) = 23" in l372_proof
    )
    l375_clean = (
        l375[3] == "proved"
        and l375[4] == "2"
        and "stale" not in " ".join(l375).lower()
        and "gcd(rho(mech(p,q)), 2^p - 3^q) = 1, and so does every rotation"
        in l375[1]
        and "and so does every rotation of" in l375_index
        and "**Corollary (C1_necklace).**" in l375_proof
        and "gcd(rho(vu), D(w)) = 1" in l375_proof
    )
    return declared_exactly and l372_clean and l375_clean


def run(args: argparse.Namespace) -> int:
    repo_root = args.repo_root.resolve()
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    # Replay the recorded verdict-time parent ledger.
    ledger_bytes = git_bytes(repo_root, PARENT, LEDGER)
    ledger = ledger_bytes.decode("utf-8")
    tip = parent_tip(repo_root)
    rows = {
        claim_id: ledger_row(ledger, claim_id)
        for claim_id in ("L337", "L372", "L375", "L576", "L618")
    }

    index = git_text(repo_root, PIN, f"{CLAIM}/_index.md")
    l372_index = git_text(repo_root, PIN, L372_INDEX)
    l372_proof = git_text(repo_root, PIN, L372_PROOF)
    l375_index = git_text(repo_root, PIN, L375_INDEX)
    l375_proof = git_text(repo_root, PIN, L375_PROOF)

    audit = Audit()
    audit.check(
        "Frozen L618 declares exactly the repaired dependencies",
        index.count("depends_on: [L372, L375]") == 1
        and "depends_on: [L337" not in index,
        "depends_on=[L372,L375]",
    )
    audit.check(
        "Recorded L372 row is proved tier 1 and carries only the consumed CG sentence",
        rows["L372"][3:5] == ["proved", "1"]
        and "unique nontrivial cross-level gcd through j = 16 is "
        "gcd(D_4, D_11) = 23" in rows["L372"][1],
        f"standing={rows['L372'][3]}|{rows['L372'][4]}",
    )
    audit.check(
        "Frozen L372 own proof site states the exact through-j=16 theorem",
        "Through j = 16 the unique nontrivial cross-level" in l372_proof
        and "gcd is gcd(D_4, D_11) = 23" in l372_proof
        and "Theorem CG" in l372_index,
        f"sites={L372_INDEX}:47-49,{L372_PROOF}:294-304",
    )
    audit.check(
        "Recorded L375 row is proved tier 2 and carries C1 for every rotation",
        rows["L375"][3:5] == ["proved", "2"]
        and "gcd(rho(mech(p,q)), 2^p - 3^q) = 1, and so does every rotation"
        in rows["L375"][1],
        f"standing={rows['L375'][3]}|{rows['L375'][4]}",
    )
    audit.check(
        "Frozen L375 own proof site proves rotation coprimality at stated strength",
        "and so does every rotation of" in l375_index
        and "**Corollary (C1_necklace).**" in l375_proof
        and "gcd(rho(vu), D(w)) = 1" in l375_proof,
        f"sites={L375_INDEX}:20-24,{L375_PROOF}:169-196",
    )
    audit.check(
        "Neither declared dependency is stale",
        all("stale" not in " ".join(rows[row]).lower() for row in ("L372", "L375")),
    )
    audit.check(
        "Tier-0 L337 and open L576 are lineage/identification, not dependencies",
        rows["L337"][3:5] == ["proved", "0"]
        and rows["L576"][3] == "open"
        and "depends_on: [L372, L375]" in index,
        f"L337={rows['L337'][3]}|{rows['L337'][4]}; "
        f"L576={rows['L576'][3]}|{rows['L576'][4] or '-'}",
    )
    audit.check(
        "Part-(e) repaired dependency predicate is clean",
        dependency_predicate(
            index,
            rows,
            l372_index,
            l372_proof,
            l375_index,
            l375_proof,
        ),
        f"parent_tip={tip}; ledger_sha256={sha256_bytes(ledger_bytes)}",
    )
    audit.finish("L618 DEPENDENCY CHECK: PART (e) CLEAN")

    if args.controls:
        controls = Audit()

        low_l372 = {key: value.copy() for key, value in rows.items()}
        low_l372["L372"][4] = "0"
        controls.check(
            "CONTROL FLIPPED dependency: tier-0 L372 is rejected",
            not dependency_predicate(
                index,
                low_l372,
                l372_index,
                l372_proof,
                l375_index,
                l375_proof,
            ),
        )

        open_l375 = {key: value.copy() for key, value in rows.items()}
        open_l375["L375"][3] = "open"
        controls.check(
            "CONTROL FLIPPED dependency: open L375 is rejected",
            not dependency_predicate(
                index,
                open_l375,
                l372_index,
                l372_proof,
                l375_index,
                l375_proof,
            ),
        )

        stale_l372 = {key: value.copy() for key, value in rows.items()}
        stale_l372["L372"][1] += " standing: stale"
        controls.check(
            "CONTROL FLIPPED dependency: stale L372 is rejected",
            not dependency_predicate(
                index,
                stale_l372,
                l372_index,
                l372_proof,
                l375_index,
                l375_proof,
            ),
        )
        controls.finish("L618 DEPENDENCY CHECK: ALL CONTROLS FLIPPED")

    summary = {
        "pin": PIN,
        "parent": PARENT,
        "parent_tip": tip,
        "ledger_sha256": sha256_bytes(ledger_bytes),
        "rows": {
            claim_id: {"status": row[3], "tier": row[4] or None}
            for claim_id, row in rows.items()
        },
        "declared_dependencies": ["L372", "L375"],
        "part_e": "clean",
    }
    summary_path = out_dir / "dependency_summary.json"
    summary_path.write_text(json.dumps(summary, indent=2) + "\n")
    print(f"INFO  summary={summary_path}")
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--controls", action="store_true")
    return parser.parse_args()


if __name__ == "__main__":
    try:
        raise SystemExit(run(parse_args()))
    except CheckFailure as error:
        print(f"HARNESS FAILURE: {error}")
        raise SystemExit(1)
