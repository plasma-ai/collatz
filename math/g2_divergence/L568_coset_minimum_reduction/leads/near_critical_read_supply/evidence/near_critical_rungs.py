#!/usr/bin/env python3
"""CV1-clean exact enumeration of v=6 near-critical S-unit rungs.

The exhaustive search uses only integer powers and bit lengths.  It searches
all coprime pairs (A,K) with 1 <= K <= 1000 and A one of the two integers
adjacent to K*log_2(3), without ever evaluating that logarithm.  It also checks
the tier-2 L261 finite continued-fraction prefix by recurrence and exact power
comparisons.  The accompanying theorem file supplies the elementary cofinality
argument; this finite driver is evidence for the displayed cells, not for an
asymptotic assertion.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

from keyhole_common import Verdict, conductor


if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


V = 6
BOUND = (1 << (V + 1)) - 1  # 127
K_MAX = 1000

EXPECTED = [
    (84, 53),
    (233, 147),
    (317, 200),
    (401, 253),
    (485, 306),
    (569, 359),
    (653, 412),
    (737, 465),
    (821, 518),
    (886, 559),
    (1054, 665),
    (1222, 771),
    (1287, 812),
    (1371, 865),
    (1539, 971),
]

CF_PREFIX = [
    (1, 1),
    (2, 1),
    (3, 2),
    (8, 5),
    (19, 12),
    (65, 41),
    (84, 53),
    (485, 306),
    (1054, 665),
    (24727, 15601),
]


def enumerate_cells(bound: int = BOUND) -> list[tuple[int, int]]:
    rows: list[tuple[int, int]] = []
    for K in range(1, K_MAX + 1):
        power3 = 3**K
        floor_A = power3.bit_length() - 1
        # These are the only A for which 2^A and 3^K can be within a factor 2.
        for A in (floor_A, floor_A + 1):
            if math.gcd(A, K) != 1:
                continue
            D = abs((1 << A) - power3)
            if bound * D < (1 << A):
                rows.append((A, K))
    return rows


def cf_coefficients(prefix: list[tuple[int, int]]) -> list[int]:
    coeffs: list[int] = []
    for i in range(2, len(prefix)):
        p0, q0 = prefix[i - 2]
        p1, q1 = prefix[i - 1]
        p2, q2 = prefix[i]
        if (p2 - p0) % p1 or (q2 - q0) % q1:
            raise AssertionError("continued-fraction recurrence is not integral")
        ap = (p2 - p0) // p1
        aq = (q2 - q0) // q1
        if ap != aq or ap <= 0:
            raise AssertionError("continued-fraction recurrence coefficient mismatch")
        coeffs.append(ap)
    return coeffs


def row(A: int, K: int) -> dict[str, object]:
    M = 1 << A
    p3 = 3**K
    D = abs(M - p3)
    return {
        "A": A,
        "K": K,
        "side": "supercritical" if p3 > M else "subcritical",
        "D": str(D),
        "D_bits": D.bit_length(),
        "near_margin_exact": f"{BOUND * D}/{M}",
        "near_margin_floor_millionths": (BOUND * D * 1_000_000) // M,
    }


def write_outputs(out: Path, payload: dict[str, object]) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / "near_critical_rungs.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n"
    )
    lines = [
        "v=6 exact near-critical enumeration",
        f"scope: coprime (A,K), 1 <= K <= {K_MAX}",
        "criterion: 127*|2^A-3^K| < 2^A",
    ]
    for item in payload["rows"]:  # type: ignore[index]
        lines.append(
            f"({item['A']},{item['K']}) {item['side']} "
            f"D_bits={item['D_bits']} margin={item['near_margin_exact']} "
            f"floor_millionths={item['near_margin_floor_millionths']}"
        )
    (out / "near_critical_rungs.txt").write_text("\n".join(lines) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).with_name("near_critical_rungs_output"),
    )
    parser.add_argument(
        "--mutation", choices=("none", "threshold64"), default="none"
    )
    args = parser.parse_args()

    verdict = Verdict()
    bound = 64 if args.mutation == "threshold64" else BOUND
    cells = enumerate_cells(bound)
    verdict.check(
        "exact K<=1000 coprime near-critical cell list",
        cells == EXPECTED,
        {"bound": bound, "count": len(cells), "cells": cells},
    )

    coeffs = cf_coefficients(CF_PREFIX)
    determinants = [
        p1 * q0 - p0 * q1
        for (p0, q0), (p1, q1) in zip(CF_PREFIX, CF_PREFIX[1:])
    ]
    signs = [
        -1 if (1 << A) < 3**K else 1
        for A, K in CF_PREFIX
    ]
    verdict.check(
        "L261 finite CF prefix has positive integral recurrence coefficients",
        coeffs == [1, 2, 2, 3, 1, 5, 2, 23],
        coeffs,
    )
    verdict.check(
        "CF neighbors have alternating determinant one",
        all(abs(d) == 1 for d in determinants),
        determinants,
    )
    verdict.check(
        "CF sides alternate by exact 2^A versus 3^K comparison",
        all(a == -b for a, b in zip(signs, signs[1:])),
        signs,
    )
    cf_near = [
        (A, K)
        for A, K in CF_PREFIX
        if BOUND * conductor(A, K) < (1 << A)
    ]
    verdict.check(
        "certified CF prefix contains four exact near-critical rungs",
        cf_near == [(84, 53), (485, 306), (1054, 665), (24727, 15601)],
        cf_near,
    )

    # Pin the two attack cells independently of the list comparison.
    pins = []
    for A, K in ((84, 53), (233, 147)):
        D = conductor(A, K)
        pins.append((A, K, BOUND * D < (1 << A), D.bit_length()))
    verdict.check(
        "attack-rung pins are near-critical with expected bit lengths",
        pins == [(84, 53, True, 76), (233, 147, True, 226)],
        pins,
    )

    payload: dict[str, object] = {
        "scope": {"K_max": K_MAX, "coprime_only": True, "v": V},
        "criterion_bound": bound,
        "rows": [row(A, K) for A, K in cells],
        "cf_prefix": [row(A, K) for A, K in CF_PREFIX],
        "cf_coefficients_from_index_2": coeffs,
        "cf_near_critical": [list(x) for x in cf_near],
        "check_count": verdict.checks,
        "failures": verdict.failures,
    }
    write_outputs(args.out, payload)
    return verdict.exit_code()


if __name__ == "__main__":
    raise SystemExit(main())
