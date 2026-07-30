#!/usr/bin/env python3
"""Statement-fidelity, evidence-coverage, and scope attack for frozen L563."""

from __future__ import annotations

import argparse
import hashlib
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
    assert match is not None
    return "\n".join(
        line[2:] if line.startswith("  ") else line
        for line in match.group("body").splitlines()
    ).strip()


def node_statement(node: str) -> str:
    match = re.search(
        r"^### Lot 4 — L563 .*?\n(?P<body>.*?)^## The contract",
        node,
        re.M | re.S,
    )
    require(match is not None, "NODE Lot 4 block")
    assert match is not None
    return "\n".join(
        line[2:] if line.startswith("  ") else line
        for line in match.group("body").splitlines()
    ).strip()


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace(r"\|", "|")).strip()


def ledger_statement(ledger: str) -> tuple[str, str, str]:
    rows = [line for line in ledger.splitlines() if line.startswith("| L563 |")]
    require(len(rows) == 1, ("L563 ledger row count", len(rows)))
    fields = rows[0].split(" | ")
    require(len(fields) >= 7, ("ledger fields", fields))
    # The leading pipe stays attached to the id under this separator.
    # Fields are id, statement, area, status, tier, lean, link.
    require(fields[0] == "| L563", ("ledger id", fields[0]))
    return fields[1], fields[3], fields[4]


def signed_scope_defect(statement: str) -> bool:
    compact = normalize(statement)
    global_scope = (
        "c = -1 changes the affine carry's sign" in compact
        and "c = -1 the signed mirror" in compact
    )
    unsigned_q = (
        "Q_w = sum_i 3^(tau-i) (2^(a_i) - 2) 2^(A_{i-1}) >= 0"
        in compact
        and "For c = +1, Q_w =" not in compact
    )
    unsigned_peel = (
        "a_tau = 2 if gamma_w == 1 (mod 3)" in compact
        and "2^(a_tau) gamma_w - 1" in compact
        and "2^(a_tau) gamma_w - c" not in compact
    )
    return global_scope and unsigned_q and unsigned_peel


def refinement_overclaim(statement: str) -> bool:
    compact = normalize(statement)
    return (
        "IRREDUCIBLE, not merely necessary" in compact
        and "the law survives no refinement of the stratum" in compact
    )


def j_range_missing(statement: str) -> bool:
    compact = normalize(statement)
    return (
        "P(k >= j) = 4 * 2^(-3j)" in compact
        and "j >= 1" not in compact
        and "positive integer j" not in compact
    )


def run(args: argparse.Namespace) -> None:
    card = args.card.read_text()
    proof = args.proof.read_text()
    evidence_card = args.evidence_card.read_text()
    main = args.main.read_text()
    core = args.core.read_text()
    gibbs = args.gibbs.read_text()
    node = args.node.read_text()
    author_output = args.author_output.read_text()
    ledger = args.ledger.read_text()

    statement = card_statement(card)
    seeded = node_statement(node)
    require(statement == seeded, "frozen card and NODE Lot 4 statement differ")
    digest = hashlib.sha256(statement.encode()).hexdigest()

    led_statement, led_status, led_tier = ledger_statement(ledger)
    require(
        normalize(led_statement) == normalize(statement),
        "live ledger and frozen card statement differ",
    )
    require((led_status, led_tier) == ("proved", "0"), ("ledger standing", led_status, led_tier))
    require("depends_on: []" in card, "frozen card has nonempty dependencies")

    for label in "abcdefg":
        require(
            re.search(rf"^## \({label}\)", proof, re.M) is not None,
            ("proof section absent", label),
        )
    for call in (
        "section_follower",
        "section_si",
        "section_ep",
        "section_ld",
        "section_ldx",
        "section_nk",
        "gibbs_certificate.main",
    ):
        require(call in main, ("author evidence call absent", call))

    require(
        "[PASS] 1443765 exact assertions" in author_output,
        "author full assertion count mismatch",
    )
    require(
        "follower: closed form equals the unique brute-force follower on 240 signed cases"
        in author_output,
        "author follower count mismatch",
    )
    require(
        "21844 words" in author_output and "131072 entries" in author_output,
        "author EP/NK count mismatch",
    )
    require(
        "249997656895900844623021127653/250000000000000000000000000000"
        in author_output,
        "author Gibbs rational mismatch",
    )

    require(signed_scope_defect(statement), "signed-scope defect not found")
    # Direct, harness-independent arithmetic for the smallest witness.
    sign, word, budget, carry = -1, (1,), 1, -1
    modulus = 2 ** (budget + 1)
    follower = pow(3, -1, modulus) * (2**budget - carry) % modulus
    endpoint = (3 * follower + carry) // 2**budget
    deficiency = carry + 2**budget - 3
    gamma = carry * pow(2, -budget, 3) % 3
    require(
        (follower, endpoint, deficiency, gamma) == (1, 1, -2, 1),
        ("smallest signed witness", sign, word, follower, endpoint, deficiency, gamma),
    )

    # The author driver itself confirms the coverage hole: only follower() is
    # signed, while SI and EP invoke carry/simulation with their +1 defaults.
    require("for sign in (-1, 1):" in core, "signed follower loop absent")
    si_body = re.search(
        r"def section_si\(.*?\n(?P<body>.*?)^def prefix_subcritical",
        core,
        re.M | re.S,
    )
    ep_body = re.search(
        r"def section_ep\(.*?\n(?P<body>.*?)^def departure_class",
        core,
        re.M | re.S,
    )
    require(si_body is not None and ep_body is not None, "author section extraction")
    assert si_body is not None and ep_body is not None
    require("for sign in" not in si_body.group("body"), "SI unexpectedly signed")
    require("for sign in" not in ep_body.group("body"), "EP unexpectedly signed")

    require(refinement_overclaim(statement), "refinement consequence absent")
    require(
        "Split x==3 (mod 8) by x mod 32" in core
        and "for start in (3, 11, 19, 27)" in core,
        "displayed refinement test absent",
    )
    require(
        "odd part" not in core,
        "author evidence unexpectedly checks the preserving refinement",
    )
    require(j_range_missing(statement), "missing j range not detected")

    statement_sbc_count = statement.count("SBC")
    require(
        statement_sbc_count == 1
        and "Criterion SBC is deliberately ABSENT from this statement" in statement,
        ("SBC statement scope", statement_sbc_count),
    )
    require(args.sbc_lead.is_file(), "SBC lead is not outside the claim statement")

    # The evidence card discloses every float-bearing role: exploratory Gibbs
    # prints and a non-bound epsilon-reading separation.  There is no Decimal,
    # random source, or tolerance in a bound-bearing assertion.
    require(
        "only floats are in the exploratory" in evidence_card,
        "float-scope disclosure absent",
    )
    require("partition_float" in gibbs and "partition_upper" in gibbs, "Gibbs paths absent")
    require("Decimal" not in main + core + gibbs, "Decimal enters author evidence")
    require("random" not in main + core + gibbs, "randomness enters author evidence")

    # Mutation controls: each natural textual repair makes its detector red.
    repaired_sign = statement.replace(
        "Q_w = sum_i",
        "For c = +1, Q_w = sum_i",
    ).replace(
        "then gamma_{w''} = (2^(a_tau) gamma_w - 1)/3",
        "then gamma_{w''} = (2^(a_tau) gamma_w - c)/3",
    )
    require(
        not signed_scope_defect(repaired_sign),
        "signed-scope repair did not disable detector",
    )
    repaired_refinement = re.sub(
        r"so the law survives no\s+refinement of\s+the stratum",
        "so the law fails on these two displayed refinements of the stratum",
        statement,
    )
    require(
        not refinement_overclaim(repaired_refinement),
        "refinement repair did not disable detector",
    )
    repaired_j = statement.replace(
        "P(k >= j) = 4 * 2^(-3j)",
        "for every integer j >= 1, P(k >= j) = 4 * 2^(-3j)",
    )
    require(not j_range_missing(repaired_j), "j-range repair did not disable detector")

    print(f"[PASS] NODE/card statement normalized SHA-256 {digest}")
    print(
        f"[PASS] live parent-ledger statement normalized-equal; status={led_status}, "
        f"tier={led_tier}; frozen depends_on is empty"
    )
    print(
        "[FINDING] clauses (b) and (c) inherit the statement's c=-1 scope "
        "but use plus-only Q and peel formulae; c=-1,w=(1) gives "
        "r=x_end=1,Q=-2,gamma=1 and falsifies both"
    )
    print(
        "[FINDING] the author evidence checks both signs only in follower "
        "clause (a); SI and EP use the default +1 carry, leaving the false "
        "signed clauses unwatched"
    )
    print(
        "[FINDING] clause (e)'s universal no-refinement consequence is inferred "
        "from only the four mod-32 residue rows; its j range is also unstated"
    )
    print(
        "[PASS] proof headings/evidence calls cover (a)..(g), the full author "
        "counts match, Gibbs float use is disclosed/non-certificate, and SBC "
        "appears in the statement only as the deliberate absence note"
    )
    print(
        "[PASS] mutation controls: plus-side sign fence/corrected numerator, "
        "displayed-refinements-only wording, and j>=1 all disable their detectors"
    )
    print(f"[PASS] {CHECKS} exact assertions")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--card", type=Path, required=True)
    parser.add_argument("--proof", type=Path, required=True)
    parser.add_argument("--evidence-card", type=Path, required=True)
    parser.add_argument("--main", type=Path, required=True)
    parser.add_argument("--core", type=Path, required=True)
    parser.add_argument("--gibbs", type=Path, required=True)
    parser.add_argument("--sbc-lead", type=Path, required=True)
    parser.add_argument("--node", type=Path, required=True)
    parser.add_argument("--author-output", type=Path, required=True)
    parser.add_argument("--ledger", type=Path, required=True)
    return parser.parse_args()


if __name__ == "__main__":
    run(parse_args())
