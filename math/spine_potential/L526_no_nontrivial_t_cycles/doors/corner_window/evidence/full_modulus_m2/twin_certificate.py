#!/usr/bin/env python3
"""Exact twin-spend certificate for the (11,7) 3n-1 cycle through 17."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


LETTERS = (1, 1, 1, 2, 1, 1, 4)
EXPECTED = (17, 25, 37, 55, 41, 61, 91)


def v2(n: int) -> int:
    assert n != 0
    n = abs(n)
    return (n & -n).bit_length() - 1


def carry(letters: tuple[int, ...]) -> int:
    prefix = 0
    total = 0
    k = len(letters)
    for i, exponent in enumerate(letters):
        total += 3 ** (k - 1 - i) * 2**prefix
        prefix += exponent
    return total


def first_shortcut_odd_run(letters: tuple[int, ...]) -> int:
    for index, exponent in enumerate(letters):
        if exponent > 1:
            return index + 1
    return len(letters)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        default=str(Path(__file__).with_name("twin_output")),
    )
    parser.add_argument("--mutant", choices=("none", "plus_transport"), default="none")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    failures: list[str] = []
    rows: list[dict[str, object]] = []

    k = len(LETTERS)
    A = sum(LETTERS)
    delta_plus = 2**A - 3**k
    delta_twin = -delta_plus
    if (k, A, delta_plus, delta_twin) != (7, 11, -139, 139):
        failures.append("cell constants do not reproduce (7,11,-139,139)")

    for rotation in range(k):
        word = LETTERS[rotation:] + LETTERS[:rotation]
        s = carry(word)
        q, rem = divmod(s, delta_twin)
        x = EXPECTED[rotation]
        first = word[0]
        next_x = (3 * x - 1) // 2**first
        run = first_shortcut_odd_run(word)
        row = {
            "rotation": rotation,
            "letters": list(word),
            "S": s,
            "S_over_139": q,
            "expected_x": x,
            "next_x": next_x,
            "expected_next": EXPECTED[(rotation + 1) % k],
            "first_shortcut_odd_run": run,
            "v2_x_minus_1": v2(x - 1),
            "v2_x_plus_1": v2(x + 1),
        }
        rows.append(row)
        if rem or q != x:
            failures.append(f"rotation {rotation}: carry quotient mismatch")
        if v2(3 * x - 1) != first or next_x != EXPECTED[(rotation + 1) % k]:
            failures.append(f"rotation {rotation}: twin orbit mismatch")
        if run != v2(x - 1):
            failures.append(f"rotation {rotation}: minus run identity mismatch")

    # The global-minimum rotation has two shortcut blocks (a,e,b,f)=(4,1,3,3).
    a, e, b, f = 4, 1, 3, 3
    s0 = carry(LETTERS)
    r_plus_form = 2 ** (a + f) * (2**e - 1) + 3**a * (2**f - 1)
    if not (s0 == 17 * 139 and r_plus_form == 5 * 139):
        failures.append("global-minimum twin cofactor fixture mismatch")

    sign_gates = {
        "Delta_positive": delta_plus > 0,
        "plus_run_identity": a == v2(EXPECTED[0] + 1),
        "minus_run_identity": a == v2(EXPECTED[0] - 1),
        "positive_T_window_available": delta_plus > 0,
    }
    if sign_gates["Delta_positive"] or sign_gates["plus_run_identity"]:
        failures.append("the advertised plus-sign gates did not fail")
    if not sign_gates["minus_run_identity"]:
        failures.append("the twin run identity did not hold")

    if args.mutant == "plus_transport":
        # This is precisely the forbidden verbatim transport.
        if not (delta_plus > 0 and a == v2(EXPECTED[0] + 1)):
            failures.append(
                "MUTANT plus-sign theorem transported verbatim to the twin"
            )

    result = {
        "result": "PASS" if not failures else "FAIL",
        "mutant": args.mutant,
        "cell": {
            "K": k,
            "A": A,
            "Delta_plus": delta_plus,
            "Delta_twin": delta_twin,
        },
        "rotations": rows,
        "global_minimum_split": {
            "x": 17,
            "other_minimum": 41,
            "a": a,
            "e": e,
            "b": b,
            "f": f,
            "S": s0,
            "R_plus_form": r_plus_form,
        },
        "sign_gates": sign_gates,
        "failures": failures,
    }
    (out / "twin_result.json").write_text(json.dumps(result, indent=2) + "\n")
    for row in rows:
        print(
            f"rotation={row['rotation']} x={row['S_over_139']} "
            f"run={row['first_shortcut_odd_run']} "
            f"v2(x-1)={row['v2_x_minus_1']} "
            f"v2(x+1)={row['v2_x_plus_1']}"
        )
    print(
        f"global split (4,1,3,3): S={s0}=17*139; "
        f"plus-form R={r_plus_form}=5*139"
    )
    print("sign gates:", json.dumps(sign_gates, sort_keys=True))
    if failures:
        for failure in failures:
            print("FAIL:", failure)
    print("TWIN RESULT", result["result"])
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())

