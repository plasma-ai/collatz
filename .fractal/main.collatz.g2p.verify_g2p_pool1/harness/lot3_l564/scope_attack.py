#!/usr/bin/env python3
"""Statement-fidelity and smallest-boundary attack for frozen L564."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import re
from pathlib import Path


CHECKS = 0


def require(condition: bool, message: object) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def card_statement(card: str) -> str:
    match = re.search(r"^statement: \|\n(?P<body>.*?)^status:", card, re.M | re.S)
    require(match is not None, "card statement block")
    lines = match.group("body").splitlines()
    return "\n".join(line[2:] if line.startswith("  ") else line for line in lines).strip()


def node_statement(node: str) -> str:
    match = re.search(
        r"^### Lot 3 — L564 .*?\n(?P<body>.*?)^### Lot 4 — L563 ",
        node,
        re.M | re.S,
    )
    require(match is not None, "NODE Lot 3 block")
    lines = match.group("body").splitlines()
    return "\n".join(line[2:] if line.startswith("  ") else line for line in lines).strip()


def has_tau_one_defect(statement: str) -> bool:
    promises = (
        "with a word witness\n    for every tau <= 53" in statement
        or "with a word witness for every tau <= 53" in statement
    )
    words = set(itertools.product((1, 2), repeat=1))
    stems = {(2,), (1,)}
    return promises and not (words - stems)


def has_false_power_line(proof: str) -> bool:
    return "3^19 = 1162261467 > Y" in proof and 3**19 < 5_000_000_000


def run(args: argparse.Namespace) -> None:
    card_text = args.card.read_text()
    proof_text = args.proof.read_text()
    node_text = args.node.read_text()
    table_text = args.table.read_text()

    statement = card_statement(card_text)
    seeded = node_statement(node_text)
    require(statement == seeded, "frozen card and NODE Lot 3 statement differ")
    digest = hashlib.sha256(statement.encode()).hexdigest()

    require("depends_on: []" in card_text, "frozen card has nonempty dependency list")
    require(
        "The source-registry label `L405` is provenance only" in card_text,
        "registry-provenance fence absent",
    )

    require(has_tau_one_defect(statement), "tau=1 empty-inventory defect not found")
    require(
        re.search(
            r"^\s*1\s+2\s+1\s+>5000000000\s+>5000000000\s+>5000000000\s*$",
            table_text,
            re.M,
        )
        is not None,
        "tau=1 table row unexpectedly supplies a witness",
    )
    require(
        "least-positive-odd off-stem minima CERTIFIED (value <= Y) for tau in 1..53 with no gaps"
        in table_text,
        "false frozen certification sentence absent",
    )
    require(has_false_power_line(proof_text), "false 3^19 proof line absent")

    repaired_statement = statement.replace(
        "with a word witness\n    for every tau <= 53",
        "with a word witness\n    for every 2 <= tau <= 53",
    )
    require(
        not has_tau_one_defect(repaired_statement),
        "mutation control escaped: lower-bound repair",
    )
    repaired_proof = proof_text.replace(
        "3^19 = 1162261467 > Y", "3^21 = 10460353203 > Y"
    )
    require(
        not has_false_power_line(repaired_proof),
        "mutation control escaped: corrected power",
    )

    # A second literal statement-surface boundary.  The two displayed stem
    # representatives are 1 and 2, so "below every threshold" is false at
    # the positive threshold Y=2 (the second is equal, not strictly below).
    require(
        "both\n    stems stay below every threshold at every depth" in statement,
        "unqualified every-threshold consequence absent",
    )
    one_letter_carry = 1
    second_stem_rep = one_letter_carry * pow(2, -1, 3) % 3
    require(second_stem_rep == 2, ("one-letter stem representative", second_stem_rep))
    require(
        not (second_stem_rep < 2),
        ("literal every-threshold counterexample", second_stem_rep, 2),
    )

    print(f"[PASS] NODE/card statement byte-normalized SHA-256 {digest}")
    print("[PASS] frozen depends_on is empty; L405 is expressly provenance only")
    print(
        "[FINDING] at tau=1, {1,2}^1 equals the two excluded stems; "
        "there is no off-stem minimizer and no possible word witness"
    )
    print(
        "[FINDING] the frozen table row is empty at tau=1 but its summary "
        "calls the minima certified on 1..53 with no gaps"
    )
    print(
        "[FINDING] the proof's 3^19 > 5*10^9 line is false; "
        f"3^19={3**19}"
    )
    print(
        "[FINDING] literal 'below every threshold' fails at Y=2 for the "
        "stem representative 2"
    )
    print(
        "[PASS] mutation controls: adding the lower bound tau>=2 and "
        "replacing 3^19 by 3^21 make the two defect detectors go red"
    )
    print(f"[PASS] {CHECKS} exact assertions")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--card", type=Path, required=True)
    parser.add_argument("--proof", type=Path, required=True)
    parser.add_argument("--table", type=Path, required=True)
    parser.add_argument("--node", type=Path, required=True)
    return parser.parse_args()


if __name__ == "__main__":
    run(parse_args())
