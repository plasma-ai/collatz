#!/usr/bin/env python3
"""Exact PR-2/R-8 budget-row breadth probe (stdlib only)."""

import argparse
import json


# ((A,K),(Aprev,Kprev), expected floor, expected ceil, role)
ROWS = [
    ((19, 12), (8, 5), 360, 361, "licensed attainment 1"),
    ((84, 53), (65, 41), 10493, 10494, "licensed attainment 2"),
    ((149, 94), (84, 53), 12817, 12818, "corrected row 1"),
    ((233, 147), (149, 94), 3690, 3691, "corrected row 2"),
    # This intentionally follows the survey's recorded nonconsecutive pair.
    ((485, 306), (84, 53), 117057, 117058, "corrected row 3"),
    ((1054, 665), (485, 306), 5604989, 5604990, "corrected row 4"),
]


def conductor(A: int, K: int) -> int:
    return abs((1 << A) - 3**K)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    out = []
    for current, previous, expected_floor, expected_ceil, role in ROWS:
        A, K = current
        Ap, Kp = previous
        D, Dp = conductor(A, K), conductor(Ap, Kp)
        t = A + Ap - 2
        numerator, denominator = 1 << t, D * Dp
        floor, remainder = divmod(numerator, denominator)
        ceil = floor + (remainder != 0)
        assert floor == expected_floor
        assert ceil == expected_ceil
        assert 0 < remainder < denominator
        out.append({
            "current": [A, K],
            "previous": [Ap, Kp],
            "t_star": t,
            "D": str(D),
            "D_previous": str(Dp),
            "numerator": str(numerator),
            "denominator": str(denominator),
            "floor": floor,
            "remainder": str(remainder),
            "ceil": ceil,
            "role": role,
        })
    payload = {"probe": "PR-2 R-8 exact budget rows", "rows_checked": len(out), "all_pass": True, "rows": out}
    with open(args.output, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print("PASS PR-2 breadth: six exact budget rows; all remainders nonzero; floors/ceils match")


if __name__ == "__main__":
    main()
