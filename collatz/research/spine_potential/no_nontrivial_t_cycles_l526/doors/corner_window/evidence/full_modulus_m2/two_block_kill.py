#!/usr/bin/env python3
"""Exact evidence for the 2.12 two-block complement-cofactor candidate.

The corner Delta is intentionally never constructed.  The corner leg checks
only the exact exponent inequalities in the proof.  Small-cell legs exhaust
all two-block compositions and reconstruct the carry sum directly.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


K_CORNER = 205632218873398596256
A_CORNER = 325919355854421968365
L_CORNER = A_CORNER - K_CORNER
T0 = 11235001691093021257301
XSTAR = 17233559145553948757361
B_CORNER = 74


def direct_carry(a: int, e: int, b: int, f: int) -> int:
    bits = [1] * a + [0] * e + [1] * b + [0] * f
    positions = [i for i, bit in enumerate(bits) if bit]
    k = len(positions)
    return sum(3 ** (k - 1 - j) * 2**q for j, q in enumerate(positions))


def closed_carry(a: int, e: int, b: int, f: int) -> int:
    k = a + b
    return 3**k + 2**a * 3**b * (2**e - 1) - 2 ** (k + e)


def cofactor(a: int, e: int, b: int, f: int, mutant: str) -> int:
    second = 2**f - 1
    if mutant == "bad_identity":
        second = 2**f + 1
    return 2 ** (a + f) * (2**e - 1) + 3**a * second


def block_landing(x: int, a: int, e: int) -> tuple[int, int]:
    numerator = 3**a * (x + 1) - 2**a
    denominator = 2 ** (a + e)
    return divmod(numerator, denominator)


def shortcut_prefix(x: int, bits: list[int]) -> tuple[bool, int]:
    y = x
    for bit in bits:
        if (y & 1) != bit:
            return False, y
        y = (3 * y + 1) // 2 if bit else y // 2
    return True, y


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        default=str(Path(__file__).with_name("output")),
        help="artifact destination (default: output/ beside this script)",
    )
    parser.add_argument(
        "--mutant",
        choices=("none", "bad_identity", "no_minimum", "sign_blind"),
        default="none",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    failures: list[str] = []
    checks: list[dict[str, object]] = []

    def check(name: str, condition: bool, detail: object = "") -> None:
        checks.append({"name": name, "pass": bool(condition), "detail": detail})
        if not condition:
            failures.append(f"{name}: {detail}")

    # Exhaustive algebra and direct carry reconstruction on all small
    # positive two-block compositions.
    algebra_rows = 0
    divisible_rows = 0
    realized_rows = 0
    quotient_rows = 0
    first_counterexample: dict[str, int] | None = None
    for k in range(2, 12):
        for ell in range(2, 12):
            delta = 2 ** (k + ell) - 3**k
            for a in range(1, k):
                b = k - a
                for e in range(1, ell):
                    f = ell - e
                    s_direct = direct_carry(a, e, b, f)
                    s = closed_carry(a, e, b, f)
                    r = cofactor(a, e, b, f, args.mutant)
                    algebra_rows += 1
                    if s_direct != s:
                        first_counterexample = {
                            "K": k,
                            "L": ell,
                            "a": a,
                            "e": e,
                        }
                        failures.append("direct carry mismatch")
                        break
                    if 3**b * r - 2**f * s != delta:
                        first_counterexample = {
                            "K": k,
                            "L": ell,
                            "a": a,
                            "e": e,
                        }
                        failures.append("complement identity mismatch")
                        break
                    if delta > 0 and s % delta == 0:
                        divisible_rows += 1
                        x = s // delta
                        if x > 0:
                            bits = [1] * a + [0] * e + [1] * b + [0] * f
                            faithful, returned = shortcut_prefix(x, bits)
                            if faithful and returned == x:
                                realized_rows += 1
                                y, rem = block_landing(x, a, e)
                                if rem == 0 and (y + 1) % 2**b == 0:
                                    quotient_rows += 1
                                    if r // delta != (y + 1) // 2**b:
                                        failures.append("cofactor quotient mismatch")
                if failures:
                    break
            if failures:
                break
        if failures:
            break
    check(
        "small-cell direct carry and complement identity exhaustive",
        not failures,
        {"rows": algebra_rows, "first_counterexample": first_counterexample},
    )
    check(
        "integral closures realize their prescribed word in tested domain",
        realized_rows == divisible_rows,
        {"divisible": divisible_rows, "realized": realized_rows},
    )
    check(
        "cofactor quotient equals (other_start+1)/2^b when applicable",
        quotient_rows == realized_rows,
        {"quotient_rows": quotient_rows, "realized": realized_rows},
    )

    # The bare exponential congruence is not intrinsically inconsistent:
    # (10)^2 at (K,A)=(2,4) closes at x=1.
    trivial_s = closed_carry(1, 1, 1, 1)
    trivial_delta = 2**4 - 3**2
    check(
        "bare m=2 congruence has a positive-cell solution",
        trivial_s == trivial_delta == 7,
        {"cell": [2, 4], "word": "1010", "S": trivial_s},
    )

    # Exact corner constants and symbolic exponent envelope.  No integer of
    # size 2^A is allocated.
    check("corner A=K+L", A_CORNER == K_CORNER + L_CORNER)
    check(
        "corner A odd gives Delta == 2 (mod 3)",
        A_CORNER % 2 == 1 and pow(2, A_CORNER, 3) == 2,
    )
    check(
        "corner window is strictly below 2^74",
        XSTAR + 1 < 2**B_CORNER,
        {"Xstar+1": XSTAR + 1, "2^74": 2**B_CORNER},
    )
    check(
        "corner floor is above 2^73 (sub-octave pin)",
        2**73 < T0,
        {"2^73": 2**73, "t0": T0},
    )
    check(
        "corner imbalance clears general-cell threshold",
        K_CORNER - L_CORNER >= 3 * B_CORNER - 1,
        {
            "K-L": K_CORNER - L_CORNER,
            "threshold": 3 * B_CORNER - 1,
        },
    )

    corner_pairs = 0
    corner_bad: list[tuple[int, int, str]] = []
    r_envelope_exp = L_CORNER + 2 * B_CORNER - 1
    delta_floor_exp = K_CORNER - B_CORNER
    for a in range(1, B_CORNER):
        for e in range(1, a + 1):
            f = L_CORNER - e
            corner_pairs += 1
            # term 1 < 2^(a+L), term 2 < 2^(2a+f).
            if a + L_CORNER > r_envelope_exp:
                corner_bad.append((a, e, "term1"))
            if 2 * a + f >= r_envelope_exp:
                corner_bad.append((a, e, "term2"))
    check(
        "all minimum/window-admissible first-block exponents fit R envelope",
        not corner_bad,
        {
            "pairs": corner_pairs,
            "R_upper_exponent": r_envelope_exp,
            "bad": corner_bad[:3],
        },
    )
    check(
        "Delta lower exponent dominates R upper exponent",
        delta_floor_exp >= r_envelope_exp,
        {
            "Delta_lower_exponent": delta_floor_exp,
            "R_upper_exponent": r_envelope_exp,
            "margin": delta_floor_exp - r_envelope_exp,
        },
    )

    # Exhaustive bounded search for a counterexample to the general-cell
    # theorem.  A candidate must already be rotated to its least block start.
    schema_cells = 0
    schema_words = 0
    schema_counterexamples: list[dict[str, int]] = []
    for k in range(2, 31):
        for ell in range(2, k + 1):
            delta = 2 ** (k + ell) - 3**k
            if delta <= 0:
                continue
            for B in range(2, 9):
                if k - ell < 3 * B - 1:
                    continue
                schema_cells += 1
                for a in range(1, k):
                    b = k - a
                    for e in range(1, ell):
                        f = ell - e
                        schema_words += 1
                        s = closed_carry(a, e, b, f)
                        if s % delta:
                            continue
                        x = s // delta
                        if x <= 0 or x + 1 >= 2**B:
                            continue
                        if not (3**k < x * delta):  # T < x
                            continue
                        y, rem = block_landing(x, a, e)
                        if rem or x > y:
                            continue
                        schema_counterexamples.append(
                            {
                                "K": k,
                                "L": ell,
                                "B": B,
                                "a": a,
                                "e": e,
                                "x": x,
                                "y": y,
                            }
                        )
    check(
        "bounded analogue search finds no general-schema counterexample",
        not schema_counterexamples,
        {
            "cells": schema_cells,
            "words": schema_words,
            "counterexamples": schema_counterexamples[:3],
        },
    )

    # Planted controls.  Each invokes exactly the unsupported inference it is
    # meant to expose and therefore must make this program fail.
    if args.mutant == "no_minimum":
        x, a, e = 5, 1, 3
        y, rem = block_landing(x, a, e)
        check(
            "MUTANT omitting least-start hypothesis still forces e<=a",
            rem == 0 and e <= a,
            {"x": x, "y": y, "a": a, "e": e, "y<x": y < x},
        )
    if args.mutant == "sign_blind":
        twin_delta = 2**11 - 3**7
        check(
            "MUTANT transports positive-Delta lower bound to twin",
            twin_delta > 0,
            {"twin_Delta": twin_delta},
        )

    result = {
        "result": "PASS" if not failures else "FAIL",
        "mutant": args.mutant,
        "checks": checks,
        "failures": failures,
        "stats": {
            "algebra_rows": algebra_rows,
            "corner_pairs": corner_pairs,
            "schema_cells": schema_cells,
            "schema_words": schema_words,
            "small_integral_closures": realized_rows,
        },
        "corner": {
            "K": K_CORNER,
            "A": A_CORNER,
            "L": L_CORNER,
            "B": B_CORNER,
            "R_upper_exponent": r_envelope_exp,
            "Delta_lower_exponent": delta_floor_exp,
        },
    }
    (out / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(
        f"algebra_rows={algebra_rows} corner_pairs={corner_pairs} "
        f"schema_words={schema_words}"
    )
    print(
        f"R < 2^{r_envelope_exp}; Delta > 2^{delta_floor_exp}; "
        f"exponent_margin={delta_floor_exp-r_envelope_exp}"
    )
    if failures:
        for failure in failures[:10]:
            print("FAIL:", failure)
    print("RESULT", result["result"])
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
