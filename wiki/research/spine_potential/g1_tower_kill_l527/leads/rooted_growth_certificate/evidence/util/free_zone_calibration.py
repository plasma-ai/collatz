#!/usr/bin/env python3
"""Exact free-zone calibration on the three filed rooted witnesses.

Every inequality decision is made with integers.  Decimal logarithms are
reported only to make the (exactly positive) slack readable.
"""

from __future__ import annotations

import argparse
import json
from decimal import Decimal, getcontext
from pathlib import Path


CASES = (
    ("n24", 30_877_535_909_344_329, 24, ((56, 9, 25), (66, 9, 25))),
    ("n25", 1_023_186_548_584_017_913, 25, ((60, 10, 28), (71, 10, 28))),
    ("n26", 116_243_230_214_582_271, 26, ((57, 11, 31), (69, 11, 31))),
    (
        "n27",
        14_083_839_511_624_275_732_040_723_641,
        27,
        ((94, 10, 28), (105, 10, 28)),
    ),
)


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    assert x > 0
    return (x & -x).bit_length() - 1


def orbit(n: int, cap: int = 10_000) -> tuple[list[int], int]:
    values: list[int] = []
    x = n
    first_one = -1
    for k in range(cap + 1):
        values.append(x)
        if x == 1 and first_one < 0:
            first_one = k
        # Three complete 1,2 cycles make the terminal suffix maxima exact.
        if first_one >= 0 and k >= first_one + 6:
            return values, first_one
        x = T(x)
    raise AssertionError(f"orbit cap hit for {n}")


def exact_profile(n: int, V: int) -> dict[str, object]:
    values, first_one = orbit(n)
    depths = [v2(x + 1) for x in values]
    b = [3 * d - 2 * k for k, d in enumerate(depths)]
    suffix = [0] * len(b)
    maximum = -(10**100)
    for k in range(len(b) - 1, -1, -1):
        maximum = max(maximum, b[k])
        suffix[k] = maximum

    odd_before = 0
    anchors: list[dict[str, object]] = []
    for r, (x, d) in enumerate(zip(values, depths)):
        if d >= 1 and (r == 0 or depths[r - 1] == 0):
            e = r + d
            # The final artificial cycle copy can start a run whose exit lies
            # beyond our finite suffix.  It carries no information about the
            # pre-cycle compliant prefix and is deliberately omitted, exactly
            # as in the filed finite-profile checker.
            if e >= len(values):
                continue
            pd = b[r] == suffix[r]
            q = max(0, suffix[e] + 2 * e)
            anchors.append(
                {
                    "r": r,
                    "d": d,
                    "pd": pd,
                    "Q": q,
                    "O": odd_before,
                    "value": x,
                }
            )
        odd_before += x & 1

    pdrows = [a for a in anchors if a["pd"]]
    compliant: list[dict[str, object]] = []
    for row in pdrows:
        if int(row["Q"]) <= V:
            break
        compliant.append(row)
    return {
        "bitlength": n.bit_length(),
        "convergence_clock": first_one,
        "anchors": anchors,
        "pd": pdrows,
        "compliant_prefix": compliant,
    }


def log2_ratio(numerator: int, denominator: int) -> str:
    assert numerator > 0 and denominator > 0
    getcontext().prec = 60
    value = (Decimal(numerator).ln() - Decimal(denominator).ln()) / Decimal(2).ln()
    return format(value, ".30f")


def calibrate_row(M: int, row: dict[str, object]) -> dict[str, object]:
    r, d, q, O = (int(row[key]) for key in ("r", "d", "Q", "O"))
    depth_lhs = 1 << (d + O)
    depth_rhs = 3**O * (M + 1)
    clearance_lhs = 1 << (q + 5 * O)
    clearance_rhs = 3 ** (5 * O) * (M + 1) ** 5
    assert depth_lhs <= depth_rhs
    assert q <= 5 * d
    assert clearance_lhs <= clearance_rhs
    return {
        "r": r,
        "d": d,
        "Q": q,
        "O": O,
        "post_tape": r >= M.bit_length(),
        "depth_ceiling_exact": True,
        "clearance_cap_exact": True,
        "Q_le_5d": True,
        "depth_slack_bits": log2_ratio(depth_rhs, depth_lhs),
        # This is exactly 5(L3-1)O + 5 log2(M+1) - Q.
        "clearance_cap_slack": log2_ratio(clearance_rhs, clearance_lhs),
        "exact_depth_ratio": f"{depth_rhs}/{depth_lhs}",
        "exact_clearance_ratio": f"{clearance_rhs}/{clearance_lhs}",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("free_zone_calibration.json"),
    )
    args = parser.parse_args()

    reports: list[dict[str, object]] = []
    for name, n, V, expected_post in CASES:
        profile = exact_profile(n, V)
        compliant = list(profile["compliant_prefix"])
        post = [
            (int(a["r"]), int(a["d"]), int(a["Q"]))
            for a in compliant
            if int(a["r"]) >= n.bit_length()
        ]
        assert tuple(post[:2]) == expected_post
        calibrated = [calibrate_row(n, a) for a in compliant]
        post_calibrated = [a for a in calibrated if a["post_tape"]]
        assert len(post_calibrated) >= 2
        reports.append(
            {
                "name": name,
                "n": n,
                "V": V,
                "bitlength": profile["bitlength"],
                "convergence_clock": profile["convergence_clock"],
                "compliant_pd_anchors": calibrated,
                "designed_post_tape_anchors": post_calibrated[:2],
                "minimum_designed_clearance_cap_slack": min(
                    (a["clearance_cap_slack"] for a in post_calibrated[:2]),
                    key=Decimal,
                ),
            }
        )

    payload = {
        "status": "PASS",
        "arithmetic": (
            "integer decisions; Decimal logarithms only display exact-positive slack"
        ),
        "bound": "Q <= 5(log2(3)-1)O + 5log2(M+1)",
        "exact_clearance_test": "2^(Q+5O) <= 3^(5O)(M+1)^5",
        "cases": reports,
        "scope": (
            "exact calibration on n24/n25/n26/n27; it performs no search "
            "beyond V=27 and does not turn the fixed-orbit ceiling into a "
            "word-side exclusion"
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(
        "PASS",
        "cases=n24,n25,n26,n27",
        "min_designed_slack="
        + min(
            (row["minimum_designed_clearance_cap_slack"] for row in reports),
            key=Decimal,
        ),
        f"report={args.output}",
    )


if __name__ == "__main__":
    main()
