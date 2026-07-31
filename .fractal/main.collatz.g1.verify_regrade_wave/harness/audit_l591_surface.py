#!/usr/bin/env python3
"""Reproduce the literal L591 card/evidence contradictions."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--card", type=Path, required=True)
    parser.add_argument("--evidence-json", type=Path, required=True)
    args = parser.parse_args()

    card = args.card.read_text()
    evidence = json.loads(args.evidence_json.read_text())

    denial = "The row consumes no corpus claim" in card
    statement_consumption = (
        "L381's pair" in card
        and "depends_on: [L381, L328]" in card
        and "statement's real consumption: L381's pair ledger" in card
    )
    dependency_contradiction = denial and statement_consumption

    skipped = str(evidence["details"].get("source_bytes_verified", "")).startswith(
        "SKIPPED:"
    )
    scope_claims_bytes = "certify source bytes" in str(evidence.get("scope", ""))
    evidence_contradiction = skipped and scope_claims_bytes

    print("PASS  denial_sentence_present", denial)
    print("PASS  L381_statement_consumption_present", statement_consumption)
    print(
        "REFUTATION_REPRODUCED  dependency_note_contradiction",
        dependency_contradiction,
    )
    print("PASS  default_run_records_source_bytes_skipped", skipped)
    print("PASS  payload_scope_claims_source_bytes_certified", scope_claims_bytes)
    print(
        "REFUTATION_REPRODUCED  evidence_scope_contradiction",
        evidence_contradiction,
    )
    reproduced = dependency_contradiction and evidence_contradiction
    print("RESULT", "REFUTATION_REPRODUCED" if reproduced else "NO_REFUTATION")
    return 0 if reproduced else 1


if __name__ == "__main__":
    raise SystemExit(main())
