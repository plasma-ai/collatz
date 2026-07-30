#!/usr/bin/env python3
"""Independent, disjoint audit of the rational-germ algebra.

This file deliberately imports nothing from rational_germ_probe.py.  It checks
the fixed-step and fixed-hop equations on a coefficient grid, checks the
phase-transport equation using Fraction arithmetic (so no integrality is
assumed for the transported coefficient), audits the committed anchor-collapse
formula on a disjoint larger state range, and searches both sides of the
value-ceiling hypothesis.
"""

from __future__ import annotations

import argparse
import json
import os
from fractions import Fraction


A0 = 21_805_902_836
B0 = 88_519_643
Q0 = A0 - 4 * B0


def nu2(z: int) -> int:
    if z == 0:
        raise ValueError("zero valuation")
    z = abs(z)
    out = 0
    while z % 2 == 0:
        z //= 2
        out += 1
    return out


def shortcut(z: int) -> int:
    return (3 * z + 1) // 2 if z % 2 else z // 2


def germ(z: int, aa: int | Fraction, bb: int) -> int | Fraction:
    return 4 * bb * z + aa


def hop_from_odd(z: int) -> tuple[int, int, int, int, int, int]:
    d = nu2(z + 1)
    m = (z + 1) // (2**d)
    exit_z = 3**d * m - 1
    g = nu2(exit_z)
    zp = exit_z // (2**g)
    dp = nu2(zp + 1)
    mp = (zp + 1) // (2**dp)
    return d, m, g, dp, mp, zp


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output", default=os.path.join(here, "transfer_law_audit_results.json")
    )
    parser.add_argument("--x-max", type=int, default=200_000)
    args = parser.parse_args()

    fixed_step = 0
    wrong_step = 0
    coefficients = [
        (4, 1),       # zero odd carry
        (8, 3),       # ceiling hypothesis deliberately false
        (12, 3),      # zero odd carry at a different scale
        (16, 3),      # negative odd carry
        (44, 5),
        (A0, B0),
    ]
    for aa, bb in coefficients:
        for z in range(1, 2001):
            left = 2 * germ(shortcut(z), aa, bb)
            if z % 2:
                right = 3 * germ(z, aa, bb) + 4 * bb - aa
                mutant = 3 * germ(z, aa, bb) + 4 * bb + aa
            else:
                right = germ(z, aa, bb) + aa
                mutant = germ(z, aa, bb) - aa
            if left != right:
                raise AssertionError(("fixed step", aa, bb, z))
            wrong_step += int(left != mutant)
            fixed_step += 1

    fixed_hop = 0
    wrong_hop = 0
    phase_transport = 0
    for z in range(1, 10_001, 2):
        d, m, g, dp, mp, zp = hop_from_odd(z)
        for aa, bb in coefficients:
            carry = 4 * bb * (3**d - 2**d) + aa * (2 ** (d + g) - 3**d)
            if 2 ** (d + g) * germ(zp, aa, bb) != 3**d * germ(z, aa, bb) + carry:
                raise AssertionError(("fixed hop", aa, bb, z))
            mutant = 4 * bb * (3**d + 2**d) + aa * (
                2 ** (d + g) - 3**d
            )
            wrong_hop += int(
                2 ** (d + g) * germ(zp, aa, bb)
                != 3**d * germ(z, aa, bb) + mutant
            )
            fixed_hop += 1

            transported = Fraction(
                3**d * aa + 4 * bb * (2**d - 3**d), 2 ** (d + g)
            )
            if (
                2 ** (d + g) * germ(zp, transported, bb)
                != 3**d * germ(z, aa, bb)
            ):
                raise AssertionError(("phase transport", aa, bb, z))
            phase_transport += 1

    # Disjoint state range for the committed phase-collapse formulas.
    collapse_checks = 0
    collapse_failures = 0
    exit_failures = 0
    c0 = Q0 // 8
    if Q0 != 8 * c0 or c0 % 2 != 1:
        raise AssertionError("bad committed offset")
    for z in range(1, args.x_max, 2):
        d, m, _, _, _, _ = hop_from_odd(z)
        expected = 3 + nu2(B0 * m + c0) if d == 1 else 3
        collapse_failures += int(nu2(int(germ(z, A0, B0))) != expected)
        exit_z = 3**d * m - 1
        exit_failures += int(nu2(int(germ(exit_z, A0, B0))) != 2)
        collapse_checks += 1

    # Audit the one-step domination used in CP2.  This is stronger than merely
    # checking the final sampled D value: it checks the exact inductive premise.
    domination_checks = 0
    domination_failures = 0
    for bb in range(1, 30):
        for aa in (4 * bb, 4 * bb + 1, 8 * bb, 20 * bb + 4):
            for z in range(1, 1000):
                gz = int(germ(z, aa, bb))
                gn = int(germ(shortcut(z), aa, bb))
                if z % 2:
                    domination_failures += int(2 * gn > 3 * gz)
                else:
                    domination_failures += int(gn > gz)
                domination_checks += 1

    # Exhaustive small search outside a>=4b.  Record the first k=1 breach of
    # 2^(3 v2(G(Tx))-2) <= G(x)^3; the known (8,3,1) witness must occur.
    outside_breaches: list[dict[str, int]] = []
    for bb in range(1, 20):
        for aa in range(1, 4 * bb):
            for z in range(1, 100, 2):
                gx = int(germ(z, aa, bb))
                gn = int(germ(shortcut(z), aa, bb))
                score = 3 * nu2(gn) - 2
                if score >= 0 and 2**score > gx**3:
                    outside_breaches.append(
                        {"a": aa, "b": bb, "x": z, "score": score, "Gx": gx}
                    )
                    break
            if outside_breaches:
                break
        if outside_breaches:
            break

    if (
        wrong_step == 0
        or wrong_hop == 0
        or collapse_failures
        or exit_failures
        or domination_failures
        or not outside_breaches
    ):
        raise AssertionError(
            {
                "wrong_step": wrong_step,
                "wrong_hop": wrong_hop,
                "collapse_failures": collapse_failures,
                "exit_failures": exit_failures,
                "domination_failures": domination_failures,
                "outside_breaches": outside_breaches,
            }
        )

    result = {
        "status": "PASS",
        "independence": "imports no code or data from rational_germ_probe.py",
        "fixed_step_checks": fixed_step,
        "fixed_hop_checks": fixed_hop,
        "phase_transport_fraction_checks": phase_transport,
        "committed_anchor_collapse_checks": collapse_checks,
        "committed_anchor_collapse_failures": collapse_failures,
        "committed_exit_failures": exit_failures,
        "cp2_inductive_domination_checks": domination_checks,
        "cp2_inductive_domination_failures": domination_failures,
        "first_outside_hypothesis_breach": outside_breaches[0],
        "mutation_counts": {
            "wrong_step_carry": wrong_step,
            "wrong_hop_2d_sign": wrong_hop,
        },
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print(
        "PASS transfer_law_audit "
        f"steps={fixed_step} hops={fixed_hop} "
        f"phase={phase_transport} collapse={collapse_checks}"
    )
    print(f"output={os.path.abspath(args.output)}")


if __name__ == "__main__":
    main()
