#!/usr/bin/env python3
"""Check L610's repaired certification and conditionality surfaces."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--card", type=Path, required=True)
    parser.add_argument("--main-json", type=Path, required=True)
    args = parser.parse_args()

    card = " ".join(args.card.read_text().split())
    payload = json.loads(args.main_json.read_text())
    checks = {
        "upper_enclosure_scope_disclosed": (
            "upper enclosure crossing a threshold cannot certify" in card
            and "certify only that the upper enclosure crosses the threshold" in card
        ),
        "lower_enclosure_keeper_named": (
            "LOWER enclosures by the adopted keeper leg" in card
            and "Leg A proves `log c_M >= 11`" in card
        ),
        "A4_C2_C3_conditionals_explicit": (
            "stated as explicit conditionals on repaired L591(A.4)" in card
            and "(C.2) (the" in card
            and "(C.3) (the" in card
            and "conditional on those clauses and nothing stronger" in card
        ),
        "main_author_scope_not_overstated": (
            "no more than this is claimed for the committed" in card
            and "author scripts" in card
        ),
        "fresh_main_passed": bool(payload.get("all_pass")),
        "fresh_main_grid_coefficient_9_4e13": (
            payload["linear_ceiling_certificates"][
                "least_certified_gamma_to_M_1e100"
            ]
            == 94_000_000_000_000
        ),
        "fresh_main_7_5e13_control_fires": (
            not payload["linear_ceiling_certificates"][
                "plan_line_7_5e13_to_M_1e100"
            ]["certified"]
        ),
    }
    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}  {name}")
    passed = all(checks.values())
    print("RESULT", "PASS" if passed else "FAIL")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
