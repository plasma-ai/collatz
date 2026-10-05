#!/usr/bin/env python3
"""Exact T7 probe: can R3's base-8 coset symmetry cross a C-cage word?

Verdict checked here: NO.  A depth-2 hop shifts the normalized deviation by
one base-8 digit, exactly as R3 needs.  The first depth-1 hop instead introduces
a prefix/conductor-dependent inhomogeneous term.  Hence finite caged depth-2
runs do not concatenate into the single eventually-periodic base-8 digit stream
on which ``-1 in <8> mod 3^v`` acts.

The breaking hop is inhabited by the genuine fixed-origin all-odd prefix with
depths (1,1,1,1,2,2,1): its 41 -> 593 hop is a non-ride 22 hop satisfying
C-cage, and the following 593 -> 4615 depth-1 choice is the exact break.

Usage:
    python3 c_cage_transport_probe.py
    python3 c_cage_transport_probe.py --output /tmp/report.json
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def v2(n: int) -> int:
    if n == 0:
        return 10**9
    n = abs(n)
    return (n & -n).bit_length() - 1


def residue_2adic(x: Fraction, modulus: int) -> int:
    assert x.denominator & 1
    return (x.numerator * pow(x.denominator, -1, modulus)) % modulus


def shift_2adic(x: Fraction, e: int) -> tuple[Fraction, int]:
    modulus = 1 << e
    r = residue_2adic(x, modulus)
    return (x - r) / modulus, r


def pt_child(D: int, b: int, d: int, d_next: int) -> tuple[int, int]:
    e = 1 + d_next
    Pn = 3 ** (D + d)
    A = 3**d * b + 1
    j = (-A * pow(Pn, -1, 1 << e)) % (1 << e)
    num = A + j * Pn
    assert num % (1 << e) == 0
    return num >> e, j


def fixed_origin_states(depths: tuple[int, ...]) -> list[dict[str, int]]:
    D = H = C = 0
    out = []
    for i in range(len(depths) - 1):
        d, dn = depths[i], depths[i + 1]
        C = 3**d * C + (1 << H)
        D += d
        H += 1 + dn
        P = 3**D
        b = C * pow(1 << H, -1, P) % P
        out.append({"N": i + 1, "D": D, "H": H, "b": b, "d": dn})
    return out


def u_of(st: dict[str, int]) -> tuple[Fraction, int]:
    M = st["D"] + st["d"]
    A = 3 ** st["d"] * st["b"] + 1
    return Fraction(-A, 3**M), M


def move_check(current: dict[str, int], child: dict[str, int]) -> dict[str, object]:
    d_next = child["d"]
    assert child["D"] == current["D"] + current["d"]
    predicted_b, j = pt_child(current["D"], current["b"], current["d"], d_next)
    assert predicted_b == child["b"]
    u, M = u_of(current)
    shifted, r = shift_2adic(u, 1 + d_next)
    u_pred = shifted - Fraction(1, 3 ** (M + d_next))
    u_child, M_child = u_of(child)
    assert M_child == M + d_next
    assert u_pred == u_child
    return {
        "from_N": current["N"],
        "to_N": child["N"],
        "from_b": current["b"],
        "to_b": child["b"],
        "d_next": d_next,
        "j": j,
        "M": M,
        "shift_residue": r,
        "u": str(u),
        "u_child": str(u_child),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_name("c_cage_transport_output.json"),
    )
    args = parser.parse_args()

    depths = (1, 1, 1, 1, 2, 2, 1)
    states = fixed_origin_states(depths)
    assert [s["b"] for s in states] == [1, 1, 1, 41, 593, 4615]
    assert all(s["b"] & 1 for s in states)

    cage_from, cage_to, break_to = states[3], states[4], states[5]
    assert (cage_from["d"], cage_to["d"], break_to["d"]) == (2, 2, 1)
    cage = move_check(cage_from, cage_to)
    breaking = move_check(cage_to, break_to)

    # The 41 -> 593 hop is a genuine non-ride 22 hop and satisfies C-cage.
    assert cage["j"] != 0
    cage_valuation = v2(cage_from["b"] ** 2 - 1)
    assert cage_valuation in (3, 4)

    # R3 normalization: y=(u-8*3^{-M})/2.
    u0, M0 = u_of(cage_from)
    u1, M1 = u_of(cage_to)
    y0 = (u0 - Fraction(8, 3**M0)) / 2
    y1 = (u1 - Fraction(8, 3**M1)) / 2
    _, r8 = shift_2adic(u0, 3)
    sigma = r8 // 2
    assert r8 in (0, 2, 4, 6)
    assert y1 == (y0 - sigma) / 8

    # At the next depth-1 hop the correct formula has a new source term.
    u2, M2 = u_of(break_to)
    y2 = (u2 - Fraction(8, 3**M2)) / 2
    _, r4 = shift_2adic(u1, 2)
    correct_depth1 = y1 / 4 - Fraction(1, 2 * 3**M1) - Fraction(r4, 8)
    assert y2 == correct_depth1

    # The false transport would consume one base-8 digit.  It fails exactly
    # here, and the nonzero defect is retained in the report.
    false_sigma = r4 // 2
    false_base8 = (y1 - false_sigma) / 8
    defect = y2 - false_base8
    assert defect != 0

    report = {
        "result": "PASS",
        "verdict": "FAILS TO TRANSPORT",
        "subclass_killed": "none",
        "inhabited_prefix_depths": list(depths),
        "states": states,
        "cage_hop": {
            **cage,
            "v2_b_squared_minus_1": cage_valuation,
            "nonride_22": True,
            "base8_digit": sigma,
            "identity": "y_next=(y-sigma)/8",
        },
        "breaking_hop": {
            **breaking,
            "r_mod_4": r4,
            "correct_identity": "y_next=y/4-3^{-M}/2-r/8",
            "false_base8_defect": str(defect),
        },
        "mechanism_obstruction": (
            "C-cage constrains non-ride 22 cells but does not remove depth-1 "
            "hops.  A depth-1 hop changes the radix from 8 to 4 and injects "
            "the prefix-dependent term -3^{-M}/2, so there is no single "
            "eventually-periodic base-8 rational tail or fixed denominator "
            "coset to which the -1 involution can be applied."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(
        "C-CAGE TRANSPORT PASS (negative verdict): inhabited nonride 22 hop "
        "41->593 is caged; next depth-1 hop 593->4615 has nonzero base-8 "
        f"transport defect {defect}"
    )
    print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
