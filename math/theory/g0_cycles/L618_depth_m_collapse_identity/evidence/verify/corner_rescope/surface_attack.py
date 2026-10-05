#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Frozen-byte statement/dependency-surface attack for L618.

This program has two logically separate duties:

* verify that the advertised self-containment repair really removed every
  load-bearing L337 use from the statement and proof; and
* treat the proof dossier's implementation-count sentence as the
  reproducibility claim that ``wiki/verification.md`` says it is.

The second attack succeeds when the frozen sentence claims three independent
implementations but the complete frozen claim tree preserves only two programs
that audit the four L618 clauses.  The unrelated size-law lead is enumerated
and excluded by its own stated target and by the missing clause carriers.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess

from common import Audit, CLAIM, CheckFailure, PIN, git_text, require


INDEX = f"{CLAIM}/_index.md"
PROOF = f"{CLAIM}/_proof.md"
PRIOR_REPORT = f"{CLAIM}/evidence/verify/report.md"

EXPECTED_L337_LINES = {
    INDEX: {
        9: "prior occurrences",
        24: "recorded at L337",
        30: "also recorded",
        87: "was a declared",
        94: "demoted to prior-occurrence lineage",
    },
    PROOF: {
        20: "record those results' prior",
        34: "prior occurrence",
        87: "records prior corpus occurrence",
        90: "This is exactly L337",
        113: "prior occurrences, not load-bearing premises",
        260: "L337(N6) records",
    },
}


def numbered_hits(text: str, needle: str) -> dict[int, str]:
    return {
        number: line
        for number, line in enumerate(text.splitlines(), start=1)
        if needle in line
    }


def exact_l337_inventory(index: str, proof: str) -> tuple[bool, list[str]]:
    observations: list[str] = []
    okay = True
    for path, text in ((INDEX, index), (PROOF, proof)):
        hits = numbered_hits(text, "L337")
        expected = EXPECTED_L337_LINES[path]
        if set(hits) != set(expected):
            okay = False
        for line_number, line in sorted(hits.items()):
            observations.append(f"{path}:{line_number}: {line.strip()}")
            token = expected.get(line_number)
            if token is None or token not in line:
                # Two deliberately wrapped lineage sentences put their
                # qualifying word on the adjacent line.
                lines = text.splitlines()
                window = " ".join(
                    lines[max(0, line_number - 2) : min(len(lines), line_number + 2)]
                )
                if token is None or token not in window:
                    okay = False
    return okay, observations


def self_contained(index: str, proof: str) -> bool:
    inventory_ok, _ = exact_l337_inventory(index, proof)
    exact_dependencies = index.count("depends_on: [L372, L375]") == 1
    forbidden = (
        "Imports: L337" in proof
        or "depends_on: [L337" in index
        or "by L337(N2)" in proof
        or "from L337(N6)" in proof
    )
    local_wronskian = all(
        token in proof
        for token in (
            "W_n=\\det(v_n,v_{n-1})",
            "=-B_nW_{n-1}",
            "W_1=-2",
            "Thus the adjacent Wronskian used in clause (i) is proved inside L618.",
        )
    )
    local_divisor_law = all(
        token in proof
        for token in (
            "Let \\(g=\\gcd(D_i,D_j)\\)",
            "\\(g\\) is odd",
            "\\(3\\nmid g\\)",
            "\\gcd(D_i,D_j)\\mid\\gcd(2^d-1,3^d-1)",
        )
    )
    w2s_is_derived_here = (
        "For \\(r=j-2\\), (2) gives \\(K_{j-2,j}=A_j\\)" in proof
        and "so (3) is exactly L576's W2S" in proof
    )
    return (
        inventory_ok
        and exact_dependencies
        and not forbidden
        and local_wronskian
        and local_divisor_law
        and w2s_is_derived_here
    )


def claim_python_paths(repo_root: Path) -> list[str]:
    result = subprocess.run(
        [
            "git",
            "-C",
            str(repo_root),
            "ls-tree",
            "-r",
            "--name-only",
            PIN,
            "--",
            CLAIM,
        ],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=60,
    )
    return sorted(
        line for line in result.stdout.splitlines() if line.endswith(".py")
    )


def whole_clause_programs(repo_root: Path, paths: list[str]) -> list[str]:
    eligible: list[str] = []
    for path in paths:
        text = git_text(repo_root, PIN, path)
        if path.endswith("/evidence/main.py"):
            require(
                all(
                    token in text
                    for token in (
                        "clause_i_K_by_rational_elimination",
                        "clause_ii_matching_sum_m_le_6",
                        "clause_iii_gcd_law_all_pairs",
                        "clause_iv_depth3_closed_form",
                    )
                ),
                "author evidence no longer carries all four clause checks",
            )
            eligible.append(path)
        elif path.endswith("/evidence/verify/main.py"):
            require(
                all(
                    token in text
                    for token in (
                        "Leg B transfer determinant",
                        "Leg B recursive matching K",
                        "Leg D gcd(K_r,j,D_j)",
                        "Leg E depth-2 and depth-3 closed forms",
                    )
                ),
                "earlier batch's verifier no longer carries all four clause checks",
            )
            eligible.append(path)
        else:
            # The only other program is explicitly a size-law lead.  It
            # computes K and size/valuation fixtures, but has no rho,
            # transfer-determinant, or matching-sum implementation.
            require(
                path.endswith(
                    "/leads/size_law_addendum_package/evidence/"
                    "size_law_135/probe.py"
                ),
                f"unclassified frozen Python carrier: {path}",
            )
            require(
                "L618 size-law lead" in text
                and "rho(" not in text
                and "matching" not in text
                and "transfer determinant" not in text,
                "size-law lead unexpectedly became a four-clause verifier",
            )
    return eligible


def provenance_witness(proof: str, eligible_count: int) -> bool:
    claim = (
        "Clauses verified by three independent implementations" in proof
        and "a fourth, methodologically distinct check" in proof
    )
    return claim and eligible_count < 3


def run(args: argparse.Namespace) -> int:
    repo_root = args.repo_root.resolve()
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    index = git_text(repo_root, PIN, INDEX)
    proof = git_text(repo_root, PIN, PROOF)
    prior_report = git_text(repo_root, PIN, PRIOR_REPORT)
    audit = Audit()

    inventory_ok, inventory = exact_l337_inventory(index, proof)
    audit.check(
        "Self-containment: all 11 L337 mentions are lineage or repair history",
        inventory_ok and len(inventory) == 11,
        f"hits={len(inventory)}",
    )
    audit.check(
        "Self-containment: depends_on is exactly [L372, L375]",
        index.count("depends_on: [L372, L375]") == 1
        and "depends_on: [L337" not in index,
    )
    audit.check(
        "Self-containment: Wronskian, divisor law, and W2S specialization are local",
        self_contained(index, proof),
        "L576 is identification after local derivation",
    )

    python_paths = claim_python_paths(repo_root)
    eligible = whole_clause_programs(repo_root, python_paths)
    audit.check(
        "Reproducibility inventory: complete frozen claim tree has three Python programs",
        len(python_paths) == 3,
        f"paths={python_paths}",
    )
    audit.check(
        "Reproducibility inventory: only two programs audit all four L618 clauses",
        len(eligible) == 2,
        f"eligible={eligible}",
    )
    witness = provenance_witness(proof, len(eligible))
    audit.check(
        "Surface attack exhibits unsupported three-implementation sentence",
        witness,
        f"witness={PROOF}:24-28; preserved_whole_clause_programs={len(eligible)}",
    )
    normalized_prior_report = " ".join(prior_report.split())
    audit.check(
        "Prior frozen verifier independently disclosed the same exact surface",
        all(
            token in normalized_prior_report
            for token in (
                "unsupported provenance sentence found",
                "three independent implementations",
                "not reproducible from this frozen package",
            )
        ),
        f"corroboration={PRIOR_REPORT}:1018-1026",
    )
    audit.finish("L618 SURFACE ATTACK: EXACT PROVENANCE WITNESS EXHIBITED")

    if args.controls:
        controls = Audit()
        repaired_proof = proof.replace(
            "Clauses verified by three independent implementations\n"
            "(different continued-fraction derivations, different \\(\\rho\\) evaluations,\n"
            "same integers); a fourth, methodologically distinct check (exact rational\n"
            "elimination of the continuant from the \\((\\rho,D)\\) pairs) rides the\n"
            "evidence.",
            "The author executable and the frozen batch verifier independently check\n"
            "the clauses; exact rational elimination also rides the author evidence.",
        )
        require(repaired_proof != proof, "provenance repair mutation did not apply")
        controls.check(
            "CONTROL FLIPPED provenance: accurate two-program sentence defeats attack",
            not provenance_witness(repaired_proof, len(eligible)),
        )

        poisoned_proof = proof.replace(
            "**Standing: candidate proof, author-recorded (tier 0); the independent\n"
            "adversarial audit is the Roadmap's open act.** Imports: L372(iii)",
            "**Standing: candidate proof, author-recorded (tier 0); the independent\n"
            "adversarial audit is the Roadmap's open act.** Imports: L337(N2), L372(iii)",
        )
        require(poisoned_proof != proof, "self-containment mutation did not apply")
        controls.check(
            "CONTROL FLIPPED self-containment: planted load-bearing L337 is rejected",
            not self_contained(index, poisoned_proof),
        )

        poisoned_index = index.replace(
            "depends_on: [L372, L375]",
            "depends_on: [L337, L372, L375]",
        )
        require(poisoned_index != index, "depends_on mutation did not apply")
        controls.check(
            "CONTROL FLIPPED dependency list: planted tier-0 L337 is rejected",
            not self_contained(poisoned_index, proof),
        )
        controls.finish("L618 SURFACE ATTACK: ALL CONTROLS FLIPPED")

    summary = {
        "pin": PIN,
        "l337_hits": inventory,
        "python_paths": python_paths,
        "whole_clause_programs": eligible,
        "provenance_witness": f"{PROOF}:24-28",
        "self_containment_repair_survived": self_contained(index, proof),
    }
    summary_path = out_dir / "surface_summary.json"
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
