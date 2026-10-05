#!/usr/bin/env python3
"""Independent exhaustive audit of the guarded three-lift averages.

Unlike ``guarded_three_lift.py``, this checker does not construct a
fixed-modulus Markov operator.  It enumerates every higher ternary lift of a
root class modulo 3^(k+H), applies reverse arithmetic to those lifted residues,
and divides the raw counts by 3^H.  Agreement through H layers verifies that
the operator's 1/3 three-lift weights and residue transitions really represent
class-root multiplicity rather than a fictitious deterministic digit.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


def text(value: Fraction) -> str:
    return (
        str(value.numerator)
        if value.denominator == 1
        else f"{value.numerator}/{value.denominator}"
    )


def parse(text_value: str) -> Fraction:
    return Fraction(text_value)


def safe(parity: int, depth: int, q: int, exit_q: int, V: int) -> bool:
    return parity == 1 and (q > 3 * depth or exit_q > V)


def audit_instance(
    report: dict, *, lift_digits: int
) -> dict[str, object]:
    p = report["parameters"]
    V = int(p["V"])
    D = int(p["D"])
    k = int(p["k"])
    R = int(p["R"])
    dmax = int(p["dmax"])
    root_residue = int(p["root_residue"])
    assert lift_digits <= len(report["rows"])

    precision = k + lift_digits
    modulus = 3**precision
    root_step = 3**k
    denominator = 3**lift_digits

    # Tuple: (3-adic residue, remaining precision exponent, parity, depth,
    # q, exit_q).  The compulsory first even predecessor has already landed.
    layer: dict[tuple[int, int, int, int, int, int], int] = defaultdict(int)
    q_root = min(R, 3 * D)
    for lift in range(denominator):
        root = root_residue + root_step * lift
        after_even = (2 * root) % modulus
        layer[(after_even, precision, 0, 0, max(0, q_root - 2), -1)] += 1

    checked_rows: list[dict[str, object]] = []
    for h in range(lift_digits):
        E_raw = sum(
            count for state, count in layer.items() if state[2] == 0
        )
        O_raw = sum(
            count for state, count in layer.items() if state[2] == 1
        )
        A_raw = sum(
            count
            for state, count in layer.items()
            if safe(state[2], state[3], state[4], state[5], V)
        )
        expected = report["rows"][h]
        E = Fraction(E_raw, denominator)
        O = Fraction(O_raw, denominator)
        A = Fraction(A_raw, denominator)
        assert E == parse(expected["E"]), (h, E, expected["E"])
        assert O == parse(expected["O"]), (h, O, expected["O"])
        assert A == parse(expected["A"]), (h, A, expected["A"])

        nxt: dict[tuple[int, int, int, int, int, int], int] = defaultdict(int)
        for state, count in layer.items():
            residue, exponent, parity, depth, q, exit_q = state
            current_modulus = 3**exponent
            if parity == 0 or safe(parity, depth, q, exit_q, V):
                nxt[
                    (
                        (2 * residue) % current_modulus,
                        exponent,
                        0,
                        0,
                        max(0, q - 2),
                        -1,
                    )
                ] += count
            if residue % 3 == 2:
                new_depth = 1 if parity == 0 else depth + 1
                if new_depth <= dmax:
                    assert exponent > k
                    predecessor = (2 * residue - 1) // 3
                    new_exit = q if parity == 0 else exit_q
                    nxt[
                        (
                            predecessor,
                            exponent - 1,
                            1,
                            new_depth,
                            min(R, max(3 * new_depth, q - 2)),
                            min(R, max(0, new_exit)),
                        )
                    ] += count
        checked_rows.append(
            {
                "h_after_forced_even": h,
                "E": text(E),
                "O": text(O),
                "A": text(A),
                "raw_paths": sum(layer.values()),
            }
        )
        layer = nxt
    return {
        "parameters": p,
        "lift_digits_exhaustive": lift_digits,
        "root_lifts": denominator,
        "rows_checked": checked_rows,
        "status": "PASS",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--operator-report", type=Path, required=True)
    parser.add_argument("--lift-digits", type=int, default=8)
    parser.add_argument("--instance-index", type=int, action="append")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("independent_three_lift_audit.json"),
    )
    args = parser.parse_args()
    source = json.loads(args.operator_report.read_text())
    indexes = args.instance_index or [0, 1]
    audits = [
        audit_instance(
            source["instances"][index], lift_digits=args.lift_digits
        )
        for index in indexes
    ]
    payload = {
        "method": (
            "exhaustive root lifts modulo 3^(k+H), independent of the "
            "fixed-k operator implementation"
        ),
        "audits": audits,
        "status": "PASS",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    for audit in audits:
        p = audit["parameters"]
        print(
            "AUDIT",
            f"V={p['V']} k={p['k']} r={p['root_residue']}",
            f"lifts={audit['root_lifts']}",
            f"layers={len(audit['rows_checked'])}",
            "PASS",
        )
    print(f"PASS report={args.output}")


if __name__ == "__main__":
    main()
