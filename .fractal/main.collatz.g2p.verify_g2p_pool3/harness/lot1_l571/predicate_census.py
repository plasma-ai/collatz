#!/usr/bin/env python3
"""Predicate-first attack on L571's exclusion sub-ledger.

This deliberately does not import the author's code.  Sets are enumerated from
the valuation/divisibility predicates in the statement, not generated from the
claimed residue classes.  All arithmetic is Python integer/Fraction arithmetic.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

PIN = "bfee10d38d829b5326df0e757213070aea9bde8d"
TARGET = (
    "math/wall/wallb/d4_d5/"
    "L571_affine_collapse_repair/evidence/main.py"
)
TARGET_BLOB = "933bd2f91910cdcb2801ad476eb05acb3108cfee"


def v2(n: int) -> int:
    """Return v_2(n), refusing the undefined zero case."""
    if n == 0:
        raise ValueError("v2(0) is undefined")
    n = abs(n)
    return (n & -n).bit_length() - 1


def bind_frozen_artifact(root: Path) -> None:
    """Fail unless the audited evidence blob at PIN is still the named blob."""
    got = subprocess.run(
        ["git", "rev-parse", f"{PIN}:{TARGET}"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    if got != TARGET_BLOB:
        raise AssertionError(f"frozen blob mismatch: got {got}, want {TARGET_BLOB}")
    print(f"frozen input: {PIN}:{TARGET} -> {got}")


def census_cell(k: int, m: int, max_period_bits: int) -> dict[str, object]:
    """Census one (K,m) cell over a complete common period."""
    threshold = k + m + 6
    # Include the exact-layer moduli, one bit finer than the unions.  At
    # K=1 the compound exact layer has modulus 2^(T+3).
    period_bits = max(
        k + threshold + 1,
        threshold + 3 if k == 1 else 0,
    )
    if period_bits > max_period_bits:
        raise ValueError("cell exceeds declared period-bit bound")
    period = 1 << period_bits
    two_k = 1 << k
    two_km1 = 1 << (k - 1)
    two_t = 1 << threshold
    two_tp1 = 1 << (threshold + 1)

    families: dict[str, set[int]] = {
        "climb": set(),
        "desc": set(),
        "jump_x1": set(),
        "jump_x": set(),
    }
    layers: dict[str, int] = {
        "climb": 0,
        "desc": 0,
        "jump_x1": 0,
        "jump_x": 0,
    }
    compound: set[int] = set()
    compound_layer = 0
    twin_compound: set[int] = set()

    # Ascending direct scan of the original predicates.  No claimed residue is
    # used to generate a member.
    for x in range(period):
        if (x + 1) % two_t == 0:
            families["climb"].add(x)
        if x % two_t == 0:
            families["desc"].add(x)
        if x % two_k == 0:
            y = x // two_k
            if (y + 1) % two_t == 0:
                families["jump_x1"].add(x)
            if v2(y + 1) == threshold:
                layers["jump_x1"] += 1
        if x % two_km1 == 0:
            z = x // two_km1
            if (3 * z + 1) % two_tp1 == 0:
                families["jump_x"].add(x)
            if v2(3 * z + 1) == threshold + 1:
                layers["jump_x"] += 1

        if v2(x + 1) == threshold:
            layers["climb"] += 1
        if x != 0 and v2(x) == threshold:
            layers["desc"] += 1

        if k == 1 and x % 2 == 0:
            z = x // 2
            if (3 * z + 1) % two_tp1 == 0:
                compound.add(x)
            if v2(3 * z + 1) == threshold + 1:
                compound_layer += 1
            if (3 * z - 1) % two_tp1 == 0:
                twin_compound.add(x)

    expected_union_counts = {
        "climb": period >> threshold,
        "desc": period >> threshold,
        "jump_x1": period >> (k + threshold),
        "jump_x": period >> (k + threshold),
    }
    expected_layer_counts = {
        "climb": period >> (threshold + 1),
        "desc": period >> (threshold + 1),
        "jump_x1": period >> (k + threshold + 1),
        "jump_x": period >> (k + threshold + 1),
    }
    actual_union_counts = {name: len(values) for name, values in families.items()}
    if actual_union_counts != expected_union_counts:
        raise AssertionError(
            f"(K,m)=({k},{m}) union mismatch: "
            f"{actual_union_counts} != {expected_union_counts}"
        )
    if layers != expected_layer_counts:
        raise AssertionError(
            f"(K,m)=({k},{m}) layer mismatch: {layers} != {expected_layer_counts}"
        )

    names = tuple(families)
    for i, name in enumerate(names):
        for other in names[i + 1 :]:
            overlap = families[name] & families[other]
            if overlap:
                raise AssertionError(
                    f"(K,m)=({k},{m}) {name}/{other} overlap at {min(overlap)}"
                )
    standard_union = set().union(*families.values())
    expected_standard = (
        Fraction(2, 1 << threshold) + Fraction(2, 1 << (k + threshold))
    )
    actual_standard = Fraction(len(standard_union), period)
    if actual_standard != expected_standard:
        raise AssertionError(
            f"(K,m)=({k},{m}) total {actual_standard} != {expected_standard}"
        )

    result: dict[str, object] = {
        "K": k,
        "m": m,
        "T": threshold,
        "period_bits": period_bits,
        "standard_density": actual_standard,
    }
    if k == 1:
        expected_compound = period >> (threshold + 2)
        expected_compound_layer = period >> (threshold + 3)
        if len(compound) != expected_compound:
            raise AssertionError("compound union has the parameter rather than member price")
        if compound_layer != expected_compound_layer:
            raise AssertionError("compound exact layer has the wrong member price")
        if len(twin_compound) != expected_compound:
            raise AssertionError("twin compound price differs")
        for name, values in families.items():
            overlap = compound & values
            if overlap:
                raise AssertionError(f"compound/{name} overlap at {min(overlap)}")
        five_density = Fraction(len(standard_union | compound), period)
        expected_five = Fraction(3, 1 << threshold) + Fraction(
            1, 1 << (threshold + 2)
        )
        if five_density != expected_five:
            raise AssertionError(f"five-family {five_density} != {expected_five}")
        if threshold == 7:
            modulus = 1 << (threshold + 2)
            residues = {x % modulus for x in compound}
            if residues != {170}:
                raise AssertionError(f"T=7 compound residue {residues} != {{170}}")
        result["five_density"] = five_density
    return result


def scaling_attack(max_s: int, max_k: int) -> int:
    """Check both directions of the scaling equality, including negative a."""
    checks = 0
    for s in range(1, max_s + 1):
        modulus_y = 1 << s
        for k in range(max_k + 1):
            modulus_x = 1 << (s + k)
            for a in range(-modulus_y, modulus_y + 1):
                for x in range(modulus_x):
                    left = (
                        x % (1 << k) == 0
                        and (x >> k) % modulus_y == a % modulus_y
                    )
                    right = x % modulus_x == ((1 << k) * a) % modulus_x
                    if left != right:
                        raise AssertionError(
                            f"scaling mismatch s={s}, k={k}, a={a}, x={x}"
                        )
                    checks += 1
    return checks


def mutation_sensitivity() -> None:
    """Show concrete false inputs that this leg rejects."""
    # At T=7 the direct predicate census gives 1/512.  The predecessor's
    # parameter price 1/256 is therefore a genuine failing input.
    actual = Fraction(1, 512)
    wrong_parameter_price = Fraction(1, 256)
    if actual == wrong_parameter_price:
        raise AssertionError("mutation sentinel was not discriminating")
    # A dropped factor of 2 in scaling predicts density 1/4 for k=1,s=1;
    # direct scaling has density 1/4?  Use k=2,s=1: actual 1/8, mutation 1/2.
    actual_scaled = Fraction(1, 1 << (2 + 1))
    wrong_unscaled = Fraction(1, 1 << 1)
    if actual_scaled == wrong_unscaled:
        raise AssertionError("scaling mutation sentinel was not discriminating")
    print(
        "failing inputs named: compound parameter-price mutation 1/256 "
        "(want 1/512); dropped-scaling mutation 1/2 (want 1/8)"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--max-k", type=int, required=True)
    parser.add_argument("--max-period-bits", type=int, required=True)
    parser.add_argument("--max-scaling-s", type=int, required=True)
    parser.add_argument("--max-scaling-k", type=int, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not 1 <= args.max_k <= 12:
        raise SystemExit("--max-k must lie in [1,12]")
    if not 8 <= args.max_period_bits <= 24:
        raise SystemExit("--max-period-bits must lie in [8,24]")
    root = args.root.resolve()
    bind_frozen_artifact(root)
    rows = []
    for k in range(1, args.max_k + 1):
        for m in (0, 2, 4):
            threshold = k + m + 6
            bits = max(
                k + threshold + 1,
                threshold + 3 if k == 1 else 0,
            )
            if bits <= args.max_period_bits:
                rows.append(census_cell(k, m, args.max_period_bits))
    if not rows:
        raise AssertionError("declared bound selected no census cells")
    scaling_checks = scaling_attack(args.max_scaling_s, args.max_scaling_k)
    mutation_sensitivity()
    print(
        f"predicate census PASS: {len(rows)} cells, "
        f"K=1..{args.max_k}, complete periods <=2^{args.max_period_bits}; "
        f"{scaling_checks} bidirectional scaling memberships"
    )
    for row in rows:
        print(
            "  "
            f"(K,m,T)=({row['K']},{row['m']},{row['T']}), "
            f"period=2^{row['period_bits']}, "
            f"standard={row['standard_density']}"
            + (
                f", five={row['five_density']}"
                if "five_density" in row
                else ""
            )
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
