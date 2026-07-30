#!/usr/bin/env python3
"""Exact arithmetic probe for the affine bridge and two-prime ladder.

The probe distinguishes the algebraic finite-prefix closure rational from the
fixed point of the *actual repeated pair-prefix*.  This boundary distinction is
the registered falsifier.
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction
from pathlib import Path


def prefix_data(ds: list[int], gs: list[int], n: int) -> tuple[int, int, int]:
    """Return (H_n,D_n,C_n); requires terminal depth d_n."""
    assert len(ds) >= n + 1 and len(gs) >= n
    H = D = C = 0
    for j in range(n):
        C = 3 ** ds[j] * C + (1 << H) * ((1 << gs[j]) - 1)
        D += ds[j]
        H += gs[j] + ds[j + 1]
    return H, D, C


def periodic_data(ds: list[int], gs: list[int]) -> tuple[int, int, int]:
    return prefix_data(ds + [ds[0]], gs, len(ds))


def qmod(x: Fraction, modulus: int) -> int:
    if modulus == 1:
        return 0
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def parity_z2(x: Fraction) -> int:
    if x.denominator % 2 == 0:
        raise AssertionError(f"not a 2-adic integer in rational chart: {x}")
    return x.numerator & 1


def shortcut_q(x: Fraction) -> Fraction:
    return (3 * x + 1) / 2 if parity_z2(x) else x / 2


def parity_block(ds: list[int], gs: list[int]) -> list[int]:
    bits: list[int] = []
    for d, g in zip(ds, gs):
        bits.extend([1] * d)
        bits.extend([0] * g)
    return bits


def simulate(x: Fraction, length: int) -> tuple[Fraction, list[int]]:
    bits = []
    for _ in range(length):
        bits.append(parity_z2(x))
        x = shortcut_q(x)
    return x, bits


def tape_nu_periodic(bits: list[int]) -> Fraction:
    ones = 0
    one_period = Fraction(0)
    for k, b in enumerate(bits):
        if b:
            ones += 1
            one_period += Fraction(1 << k, 3**ones)
    ratio = Fraction(1 << len(bits), 3**ones)
    return -one_period / (1 - ratio)


def closure_checks(ds: list[int], gs: list[int], n: int) -> dict:
    H, D, C = prefix_data(ds, gs, n)
    mdag = Fraction(C, (1 << H) - 3**D)
    mod2 = 1 << H
    mod3 = 3**D
    cylinder = -C * pow(3, -D, mod2) % mod2
    b = C * pow(2, -H, mod3) % mod3
    return {
        "H": H,
        "D": D,
        "C": str(C),
        "mdagger": f"{mdag.numerator}/{mdag.denominator}",
        "two_adic": qmod(mdag, mod2) == cylinder,
        "three_adic": qmod(mdag, mod3) == b,
        "cylinder_residue": str(cylinder),
        "b_residue": str(b),
    }


def greedy_depths(n: int) -> list[int]:
    ds: list[int] = []
    D = 0
    num = den = 1
    for j in range(n):
        d = 2 if j < 74 or num < den * (j + 2) ** 2 else 1
        ds.append(d)
        D += d
        num *= 3**d
        den <<= d + 1
    return ds


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-period", type=int, required=True)
    ap.add_argument("--max-prefix", type=int, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    if not (1 <= args.max_period <= 5):
        raise SystemExit("--max-period must be in [1,5]")
    if not (4 <= args.max_prefix <= 128):
        raise SystemExit("--max-prefix must be in [4,128]")

    # 1. Exhaustive boundary-compatible periodic bridge.
    periodic_cases = 0
    periodic_failures = []
    bridge_plus_one_mutation_matches = 0
    for n in range(1, args.max_period + 1):
        for ds_t in itertools.product((1, 2), repeat=n):
            for gs_t in itertools.product((1, 2), repeat=n):
                ds, gs = list(ds_t), list(gs_t)
                H, D, C = periodic_data(ds, gs)
                m = Fraction(C, (1 << H) - 3**D)
                x = (1 << ds[0]) * m - 1
                bits_expected = parity_block(ds, gs)
                x_after, bits_seen = simulate(x, len(bits_expected))
                nu = tape_nu_periodic(bits_expected)
                ok = x_after == x and bits_seen == bits_expected and nu == x
                periodic_cases += 1
                if not ok:
                    periodic_failures.append(
                        {"ds": ds, "gs": gs, "m": str(m), "x": str(x)}
                    )
                if nu == (1 << ds[0]) * m + 1:
                    bridge_plus_one_mutation_matches += 1
    if periodic_failures:
        raise AssertionError(f"periodic affine bridge failures: {periodic_failures[:2]}")
    if bridge_plus_one_mutation_matches:
        raise AssertionError("bridge -1 -> +1 mutation escaped detection")

    # 2. Prefix congruences and nested cylinders on a structured word.
    ds = greedy_depths(args.max_prefix + 1)
    gs = [1] * args.max_prefix
    prefix_rows = []
    nested_failures = []
    previous = None
    plus_denominator_mutation_matches = 0
    for n in range(1, args.max_prefix + 1):
        row = closure_checks(ds, gs, n)
        if not row["two_adic"] or not row["three_adic"]:
            raise AssertionError(f"ladder congruence failed at N={n}")
        H, D, C = prefix_data(ds, gs, n)
        residue = int(row["cylinder_residue"])
        if previous is not None:
            Hprev, rprev = previous
            if residue % (1 << Hprev) != rprev:
                nested_failures.append(n)
        previous = (H, residue)

        bad = Fraction(C, (1 << H) + 3**D)
        if qmod(bad, 1 << H) == residue:
            plus_denominator_mutation_matches += 1
        if n <= 8 or n in (16, 32, args.max_prefix):
            prefix_rows.append({"N": n, **row})
    if nested_failures:
        raise AssertionError(f"nested cylinder failures: {nested_failures}")
    if plus_denominator_mutation_matches:
        raise AssertionError(
            "plus-denominator mutation unexpectedly preserved a 2-adic rung"
        )

    # 3. Audit the word "periodization".  Enumerate all short pair-prefixes
    # including their terminal depth.  The closure rational is computed with
    # d_n, while the literal repeated pair-prefix restarts with d_0.
    matched_total = matched_fail = mismatched_total = mismatched_return = 0
    mismatch_witness = None
    for n in range(1, args.max_period + 1):
        for ds_ext_t in itertools.product((1, 2), repeat=n + 1):
            for gs_t in itertools.product((1, 2), repeat=n):
                ds_ext, gs0 = list(ds_ext_t), list(gs_t)
                H, D, C = prefix_data(ds_ext, gs0, n)
                m = Fraction(C, (1 << H) - 3**D)
                x = (1 << ds_ext[0]) * m - 1
                literal_bits = parity_block(ds_ext[:n], gs0)
                x_after, bits_seen = simulate(x, len(literal_bits))
                returns = x_after == x and bits_seen == literal_bits
                if ds_ext[n] == ds_ext[0]:
                    matched_total += 1
                    if not returns:
                        matched_fail += 1
                else:
                    mismatched_total += 1
                    if returns:
                        mismatched_return += 1
                    elif mismatch_witness is None:
                        mismatch_witness = {
                            "N": n,
                            "depths_with_terminal": ds_ext,
                            "gaps": gs0,
                            "H_prefix_chart": H,
                            "literal_period_length": len(literal_bits),
                            "closure_m": f"{m.numerator}/{m.denominator}",
                            "start_x": f"{x.numerator}/{x.denominator}",
                            "after_literal_block": (
                                f"{x_after.numerator}/{x_after.denominator}"
                            ),
                            "bits_expected": "".join(map(str, literal_bits)),
                            "bits_seen": "".join(map(str, bits_seen)),
                        }
    if matched_fail:
        raise AssertionError(f"boundary-matched periodizations failed: {matched_fail}")
    if mismatch_witness is None:
        raise AssertionError("registered boundary-mismatch witness not found")

    # The smallest hand-checkable witness must be d0=1,d1=2,g0=1:
    # the closure uses H=3 and m=1/5, but literal repetition of pair (1,1)
    # uses H=2 and has m=1.
    hand = closure_checks([1, 2], [1], 1)
    hand_m = Fraction(1, 5)
    hand_x = Fraction(-3, 5)
    hand_after, hand_bits = simulate(hand_x, 2)
    hand_control = (
        hand["H"] == 3
        and hand["D"] == 1
        and hand["C"] == "1"
        and hand_m == Fraction(int(hand["C"]), (1 << hand["H"]) - 3)
        and hand_bits == [1, 0]
        and hand_after == Fraction(-1, 5)
        and hand_after != hand_x
    )
    if not hand_control:
        raise AssertionError("hand boundary-mismatch witness failed")

    const_H, const_D, const_C = periodic_data([2], [1])
    const_m = Fraction(const_C, (1 << const_H) - 3**const_D)
    const_x = 4 * const_m - 1
    if (const_m, const_x) != (Fraction(-1), Fraction(-5)):
        raise AssertionError("constant-word anchor failed")

    result = {
        "scope": {
            "periods_exhausted_through": args.max_period,
            "boundary_compatible_periodic_cases": periodic_cases,
            "structured_prefixes": args.max_prefix,
            "periodization_boundary_cases": matched_total + mismatched_total,
        },
        "affine_bridge": {
            "periodic_failures": periodic_failures,
            "constant_word": {"m": str(const_m), "nu": str(const_x)},
            "plus_one_mutation_matches": bridge_plus_one_mutation_matches,
        },
        "ladder_congruence": {
            "sample_rows": prefix_rows,
            "nested_failures": nested_failures,
            "plus_denominator_mutation_matches": plus_denominator_mutation_matches,
            "two_adic_all": True,
            "three_adic_all": True,
        },
        "periodization_semantics": {
            "boundary_matched_total": matched_total,
            "boundary_matched_failures": matched_fail,
            "boundary_mismatched_total": mismatched_total,
            "boundary_mismatched_accidental_returns": mismatched_return,
            "first_mismatch_witness": mismatch_witness,
            "hand_witness": {
                "depths_with_terminal": [1, 2],
                "gaps": [1],
                "closure_m": "1/5",
                "start_x": "-3/5",
                "literal_pair_period": "10",
                "after_literal_pair_period": "-1/5",
                "true_pair_period_m": "1",
            },
        },
        "mutation_controls": {
            "bridge_minus_one_to_plus_one_fired": True,
            "closure_denominator_minus_to_plus_fired": True,
            "terminal_depth_boundary_fired": True,
        },
        "verdict": "FALSIFIED_AS_PROBED",
        "repair": (
            "The affine bridge and both algebraic congruences survive.  Replace "
            "'periodization fixed point at every N' by 'finite-prefix closure "
            "rational at every N', or restrict periodic approximants to return "
            "indices d_N=d_0 before invoking the periodic sign criterion."
        ),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")

    print("BRIDGE_PACKAGE_PROBE PASS")
    print(
        f"periodic_bridge_cases={periodic_cases}; "
        f"prefix_congruences={args.max_prefix}; "
        f"periodization_cases={matched_total+mismatched_total}"
    )
    print(
        f"boundary matched failures={matched_fail}; mismatched total="
        f"{mismatched_total}; accidental returns={mismatched_return}"
    )
    print(
        "hand witness: d=(1,2),g=(1), closure m=1/5, "
        "literal 10 sends x=-3/5 to -1/5"
    )
    print("verdict=FALSIFIED_AS_PROBED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
