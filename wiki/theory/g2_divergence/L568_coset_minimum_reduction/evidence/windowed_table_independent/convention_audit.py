#!/usr/bin/env python3
"""Extract and check the frozen convention ledger for the Subject 5 product."""

from __future__ import annotations

import argparse
import ast
import json
import math
from pathlib import Path


PRIMARY_SPINE = [
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
]


def literal_assignment(path: Path, name: str):
    tree = ast.parse(path.read_text())
    for node in tree.body:
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            if any(isinstance(target, ast.Name) and target.id == name for target in targets):
                value = node.value
                return ast.literal_eval(value)
    raise AssertionError(f"{name} not found in {path}")


def l568_rungs(path: Path) -> list[tuple[int, int, int]]:
    tree = ast.parse(path.read_text())
    rows: list[tuple[int, int, int]] = []
    calls: list[tuple[int, tuple[int, int, int]]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "RUNGS"
            for target in node.targets
        ):
            rows.extend(tuple(item) for item in ast.literal_eval(node.value))
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "RUNGS"
            and node.func.attr == "append"
        ):
            calls.append((node.lineno, tuple(ast.literal_eval(node.args[0]))))
    rows.extend(item for _, item in sorted(calls))
    return rows


def require(text: str, fragment: str, label: str) -> None:
    normalized_text = " ".join(text.split())
    normalized_fragment = " ".join(fragment.split())
    if normalized_fragment not in normalized_text:
        raise AssertionError(f"missing frozen convention pin: {label}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = args.artifact

    l568_card = root / "math/g2_divergence/L568_coset_minimum_reduction/_index.md"
    l568_evidence = root / "math/g2_divergence/L568_coset_minimum_reduction/evidence/main.py"
    window_lead = root / (
        "math/g2_divergence/L568_coset_minimum_reduction/"
        "leads/window_zone_localization/_index.md"
    )
    step_lead = root / (
        "math/g2_divergence/L568_coset_minimum_reduction/"
        "leads/ladder_step_closure/_index.md"
    )
    descent_route = root / (
        "math/g2_divergence/L568_coset_minimum_reduction/"
        "routes/descend_to_base_sampling/_index.md"
    )
    l419_route = root / (
        "math/g2_divergence/L419_coset_minimum_reduction/"
        "routes/transport_window_induction/_index.md"
    )
    planted_code = root / (
        "math/g2_divergence/L419_coset_minimum_reduction/routes/"
        "planted_sunit_avoidance/evidence/main.py"
    )
    transport_code = root / (
        "math/g2_divergence/L419_coset_minimum_reduction/routes/"
        "transport_window_induction/evidence/main.py"
    )
    dlog_code = root / (
        "math/g2_divergence/L419_coset_minimum_reduction/leads/"
        "dlog_avoidance_count/evidence/main.py"
    )
    stewart = root / (
        "math/g2_divergence/L419_coset_minimum_reduction/"
        "leads/stewart_two_base_engine/_index.md"
    )

    card_text = l568_card.read_text()
    evidence_text = l568_evidence.read_text()
    window_text = window_lead.read_text()
    step_text = step_lead.read_text()
    descent_text = descent_route.read_text()
    route_text = l419_route.read_text()
    planted_text = planted_code.read_text()
    stewart_text = stewart.read_text()

    require(card_text, "the odd elements below D/2", "chain-head section")
    require(card_text, "offset-windowed, chain-deduped, per-prime family,", "shape")
    require(card_text, "+-3^b (D_{k-1})^{-1}<2>", "indexed coset family")
    require(evidence_text, "for signed in (inv_prev, d_mod - inv_prev):", "b=0 anchors")
    require(window_text, "window 2e5, rungs through (149,94)", "window length")
    require(stewart_text, "[b 2^t mod D_k]", "doubling offset convention")
    require(route_text, "the transport spine is", "canonical spine declaration")
    require(
        route_text,
        "the family has two <2>-classes per sign, indexed by the\n"
        "3-exponent modulo 2.",
        "rung-nine index warning",
    )
    require(
        route_text,
        "identify the wall-relevant offset anchors rather than generic windows",
        "unidentified consumer anchors",
    )
    require(
        descent_text,
        "minus-window\nminimizer 33363 at offset 4",
        "direction calibration",
    )

    frozen_spine = [tuple(item) for item in literal_assignment(planted_code, "ROUTE_LADDER")]
    alternate_spine = [
        tuple(item) for item in literal_assignment(transport_code, "ROUTE_LADDER")
    ]
    prose_extension = [
        tuple(item) for item in literal_assignment(dlog_code, "PROSE_EXTENSION")
    ]
    first_four = l568_rungs(l568_evidence)
    if frozen_spine != PRIMARY_SPINE:
        raise AssertionError("primary spine does not equal the frozen nine-rung spine")
    expected_first_four = [
        (5, 3, 1),
        (8, 5, 5),
        (19, 12, 13),
        (27, 17, 7153),
    ]
    if first_four != expected_first_four:
        raise AssertionError(f"L568 evidence rung prefix changed: {first_four}")
    if [tuple(item) for item in frozen_spine[5:]] != prose_extension:
        raise AssertionError("prose extension does not complete the primary spine")

    rung_rows = []
    eprime_sequence = []
    for index, (a_exp, k_exp) in enumerate(frozen_spine):
        signed_error = 2**a_exp - 3**k_exp
        rung_rows.append(
            {
                "rung": index + 1,
                "A": a_exp,
                "K": k_exp,
                "signed_error": signed_error,
                "D": abs(signed_error),
            }
        )
        if index:
            prior_a, prior_k = frozen_spine[index - 1]
            step_a, step_k = a_exp - prior_a, k_exp - prior_k
            eprime = 2**step_a - 3**step_k
            prior_error = 2**prior_a - 3**prior_k
            identity = 2**step_a * prior_error + 3**prior_k * eprime
            if identity != signed_error:
                raise AssertionError("conductor step identity failed")
            if math.gcd(abs(signed_error), abs(prior_error)) != 1:
                raise AssertionError("consecutive conductors are not coprime")
            if math.gcd(abs(eprime), abs(prior_error)) != 1:
                raise AssertionError("step error is not invertible below")
            eprime_sequence.append(eprime)
    expected_eprime = [
        1,
        -1,
        -139,
        13,
        -7153,
        -7153,
        -7153,
        420491770248316829,
    ]
    if eprime_sequence != expected_eprime:
        raise AssertionError(f"step-error chain mismatch: {eprime_sequence}")
    if not 6 * 10**42 < rung_rows[-1]["D"] < 7 * 10**42:
        raise AssertionError("last conductor is not in the frozen 6.7e42 range")

    # The route's worked direction calibration is checked with no scan.
    worked_modulus = abs(2**27 - 3**17)
    worked_previous = abs(2**19 - 3**12)
    worked = (-pow(worked_previous, -1, worked_modulus) * 2**4) % worked_modulus
    if worked != 33363:
        raise AssertionError("worked minus-window direction calibration failed")

    ledger = {
        "result": "PASS",
        "primary_reading": {
            "spine": [list(item) for item in frozen_spine],
            "degenerate_rung": [3, 2],
            "anchor": "sigma * 3^0 * D_prev^(-1) mod D",
            "offsets": "doubling exponents t in [0,200000)",
            "chain_head": "odd y with 2*y < D",
            "window_offset": 0,
            "window_length": 200000,
            "prime_family": "<2>-side only",
        },
        "rungs": rung_rows,
        "step_errors": eprime_sequence,
        "frozen_cross_checks": {
            "l568_evidence_prefix": [list(item) for item in first_four],
            "prose_extension": [list(item) for item in prose_extension],
            "worked_minus_D5077565": {
                "offset": 4,
                "representative": worked,
            },
        },
        "ambiguities_and_conflicts": [
            {
                "kind": "noncanonical_unit_rung",
                "detail": (
                    "(2,1) cannot head the frozen step-error chain; (3,2) is "
                    "the frozen transport-spine unit anchor."
                ),
            },
            {
                "kind": "alternate_frozen_route_ladder",
                "detail": (
                    "A separate retained route uses ten rungs, omits (5,3), "
                    "and calls the canonical list unadjudicated."
                ),
                "alternate": [list(item) for item in alternate_spine],
            },
            {
                "kind": "three_power_index",
                "detail": (
                    "The card writes 3^b, while the finite identity leg fixes "
                    "b=0. At (149,94) the retained route proves two <2>-classes "
                    "per sign indexed by b mod 2, so 18 b=0 rows are not an "
                    "exhaustive index-carrying family table."
                ),
            },
            {
                "kind": "window_anchor",
                "detail": (
                    "The retained route says wall-relevant offset anchors are "
                    "unidentified. Offset zero is the author-evidence anchor, "
                    "not a proved consumer-window identification."
                ),
            },
            {
                "kind": "orientation",
                "detail": (
                    "Digit recurrence runs in the halving direction, but the "
                    "window functional and worked offset use b*2^t. The primary "
                    "table follows the explicit doubling functional; the "
                    "halving-oriented alternative is emitted separately."
                ),
            },
        ],
        "pins": [
            {
                "path": "math/g2_divergence/L568_coset_minimum_reduction/_index.md",
                "lines": "36-43,47-66",
                "content": "zero-run/chain heads; signed recursive cosets; pinned shape",
            },
            {
                "path": "math/g2_divergence/L568_coset_minimum_reduction/evidence/main.py",
                "lines": "200-216",
                "content": "first four b=0 anchors +/-(D_prev)^(-1)",
            },
            {
                "path": (
                    "math/g2_divergence/L419_coset_minimum_reduction/routes/"
                    "planted_sunit_avoidance/evidence/main.py"
                ),
                "lines": "32-35,170-183",
                "content": "W=200000 and canonical nine-rung transport spine",
            },
            {
                "path": (
                    "math/g2_divergence/L419_coset_minimum_reduction/leads/"
                    "stewart_two_base_engine/_index.md"
                ),
                "lines": "67-80",
                "content": "direct doubling-offset window functional",
            },
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(ledger, indent=2, sort_keys=True) + "\n")
    print(
        "CONVENTION_AUDIT PASS "
        f"primary_rungs={len(frozen_spine)} alternate_rungs={len(alternate_spine)} "
        f"step_pairs={len(eprime_sequence)} ambiguities={len(ledger['ambiguities_and_conflicts'])}"
    )
    print(f"primary_spine={frozen_spine}")
    print(f"step_errors={eprime_sequence}")
    print(f"worked_minus_offset4={worked}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
