#!/usr/bin/env python3
"""Independent exact-arithmetic attack harness for frozen claim L567.

L567 has no author evidence of its own.  This leg reconstructs executable
parts directly from the frozen statements, without importing any claim code:

1. Exhaust the L543 depth--mantissa factorization on distinct positive odd
   pairs x,x' <= --max-x, using d(x)=v_2(x+1) and m=(x+1)/2^d.
2. Search the bounded box named on the command line for a counterexample to
   3^(2k) != |2^A-3^K| (k>=1).
3. Enumerate <2> and <8> directly modulo 3^(2k), checking index 3.
4. Compare, byte for byte, the common arithmetic-rider sentence on the frozen
   L566 and L567 cards.

All decisions use Python integers.  The finite search is attack evidence, not a
proof of the unbounded S-unit assertion; the report supplies the modular proof.

Failure inputs:
* any odd pair violating the displayed v_2 factorization or expulsion;
* any equality in the explicitly bounded S-unit search box;
* any tested modulus where <8> is not a subgroup of index 3 in <2>;
* any byte mismatch in the shared arithmetic-rider sentence.

``--negative-control`` adds one to the predicted valuation at (x,x')=(1,3).
It exits 0 only if the ordinary factorization checker detects that mutant.
"""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path


def v2_nonzero(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0) is not used")
    n = abs(n)
    return (n & -n).bit_length() - 1


def depth_mantissa(x: int) -> tuple[int, int]:
    assert x > 0 and x % 2 == 1
    d = v2_nonzero(x + 1)
    m = (x + 1) >> d
    assert m % 2 == 1
    return d, m


def predicted_difference_valuation(x: int, xp: int) -> int:
    d, m = depth_mantissa(x)
    dp, mp = depth_mantissa(xp)
    if d != dp:
        return min(d, dp)
    return d + v2_nonzero(m - mp)


def check_factorization(max_x: int, *, mutate_pair: bool = False) -> tuple[int, int]:
    odds = list(range(1, max_x + 1, 2))
    pairs = 0
    expulsion_tests = 0
    mutant_was_seen = False
    for i, x in enumerate(odds):
        for xp in odds[i + 1 :]:
            actual = v2_nonzero(x - xp)
            predicted = predicted_difference_valuation(x, xp)
            if mutate_pair and (x, xp) == (1, 3):
                predicted += 1
                mutant_was_seen = True
            if actual != predicted:
                raise AssertionError(
                    f"factorization x={x}, x'={xp}: actual={actual}, "
                    f"predicted={predicted}"
                )
            pairs += 1

            d, m = depth_mantissa(x)
            dp, mp = depth_mantissa(xp)
            # Check every nonvacuous scale l through the actual agreement.
            for ell in range(min(d, dp) + 1, actual + 1):
                expulsion_tests += 1
                if d != dp or (m - mp) % (1 << (ell - d)) != 0:
                    raise AssertionError(
                        f"expulsion x={x}, x'={xp}, l={ell}, "
                        f"(d,d')=({d},{dp}), (m,m')=({m},{mp})"
                    )
    if mutate_pair and not mutant_was_seen:
        raise AssertionError("negative-control pair lies outside --max-x")
    return pairs, expulsion_tests


def check_sunit_box(max_A: int, max_K: int, max_k: int) -> int:
    powers2 = [1 << A for A in range(max_A + 1)]
    powers3 = [3**K for K in range(max_K + 1)]
    forbidden = {3 ** (2 * k): k for k in range(1, max_k + 1)}
    checked = 0
    for A, twoA in enumerate(powers2):
        for K, threeK in enumerate(powers3):
            value = abs(twoA - threeK)
            checked += 1
            if value in forbidden:
                raise AssertionError(
                    f"S-unit rider counterexample A={A}, K={K}, "
                    f"k={forbidden[value]}, value={value}"
                )
    return checked


def generated_subgroup(base: int, modulus: int) -> set[int]:
    out: set[int] = set()
    x = 1
    while x not in out:
        out.add(x)
        x = (x * base) % modulus
    if x != 1:
        raise AssertionError("cyclic walk repeated away from identity")
    return out


def check_subgroup_indices(max_k: int) -> list[tuple[int, int, int]]:
    rows: list[tuple[int, int, int]] = []
    for k in range(1, max_k + 1):
        modulus = 3 ** (2 * k)
        two = generated_subgroup(2, modulus)
        eight = generated_subgroup(8, modulus)
        if not eight <= two:
            raise AssertionError(f"<8> is not contained in <2> mod {modulus}")
        if len(two) != 3 * len(eight):
            raise AssertionError(
                f"wrong index mod {modulus}: |<2>|={len(two)}, |<8>|={len(eight)}"
            )
        expected_two = 2 * 3 ** (2 * k - 1)
        expected_eight = 2 * 3 ** (2 * k - 2)
        if (len(two), len(eight)) != (expected_two, expected_eight):
            raise AssertionError(
                f"unexpected orders mod {modulus}: "
                f"{len(two)}, {len(eight)} vs {expected_two}, {expected_eight}"
            )
        rows.append((modulus, len(two), len(eight)))
    return rows


def arithmetic_rider_bytes(text: str) -> bytes:
    start_marker = r"\(k_1\ge1\)"
    end_marker = r"\(\langle2\rangle\)."
    start = text.index(start_marker)
    end = text.index(end_marker, start) + len(end_marker)
    return text[start:end].encode("utf-8")


def check_rider_byte_identity(root: Path) -> tuple[int, str]:
    base = root / "math" / "g2_divergence"
    l566 = (base / "L566_carry_four_gap_reduction" / "_index.md").read_text()
    l567 = (base / "L567_deep_funnel_identification" / "_index.md").read_text()
    a = arithmetic_rider_bytes(l566)
    b = arithmetic_rider_bytes(l567)
    if a != b:
        raise AssertionError(
            "L566/L567 common arithmetic-rider sentence differs bytewise"
        )
    # A tiny dependency-free digest is enough to make accidental output
    # changes visible; it is not presented as cryptographic evidence.
    checksum = sum((i + 1) * byte for i, byte in enumerate(a))
    return len(a), str(checksum)


def run(args: argparse.Namespace) -> int:
    pairs, expulsion = check_factorization(args.max_x)
    sunit_cells = check_sunit_box(args.max_A, args.max_K, args.max_k)
    subgroup_rows = check_subgroup_indices(args.subgroup_k)
    rider_bytes, checksum = check_rider_byte_identity(args.root)
    print(
        f"PASS L543 factorization: {pairs} distinct odd pairs x,x'<="
        f"{args.max_x}; {expulsion} nonvacuous expulsion scales"
    )
    print(
        f"PASS S-unit rider counterexample search: {sunit_cells} cells "
        f"(0<=A<={args.max_A}, 0<=K<={args.max_K}, 1<=k<={args.max_k})"
    )
    for modulus, order2, order8 in subgroup_rows:
        print(
            f"PASS subgroup modulus={modulus}: |<2>|={order2}, "
            f"|<8>|={order8}, index=3"
        )
    print(
        f"PASS L566/L567 arithmetic-rider byte identity: "
        f"{rider_bytes} bytes, weighted_checksum={checksum}"
    )
    return 0


def negative_control(max_x: int) -> int:
    try:
        check_factorization(max_x, mutate_pair=True)
    except AssertionError as exc:
        print(f"PASS negative control detected factorization mutant: {exc}")
        return 0
    print("FAIL negative control was not detected")
    return 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--max-x", type=int, default=2047)
    parser.add_argument("--max-A", type=int, default=400)
    parser.add_argument("--max-K", type=int, default=260)
    parser.add_argument("--max-k", type=int, default=60)
    parser.add_argument("--subgroup-k", type=int, default=5)
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()
    if args.max_x < 3 or args.max_x % 2 == 0:
        parser.error("--max-x must be an odd integer >= 3")
    for name in ("max_A", "max_K", "max_k", "subgroup_k"):
        if getattr(args, name) < 1:
            parser.error(f"--{name.replace('_', '-')} must be positive")
    if args.negative_control:
        return negative_control(args.max_x)
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
