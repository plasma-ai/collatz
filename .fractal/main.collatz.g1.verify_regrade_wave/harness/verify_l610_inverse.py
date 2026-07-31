#!/usr/bin/env python3
"""Backward-generated exact hop checks for frozen L610."""

from __future__ import annotations

import argparse
from math import gcd


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    if n == 0:
        raise ValueError("v3(0)")
    n = abs(n)
    answer = 0
    while n % 3 == 0:
        answer += 1
        n //= 3
    return answer


def bit_runs(n: int) -> int:
    bits = bin(n)[2:]
    return 1 + sum(left != right for left, right in zip(bits, bits[1:]))


def is_power_of_three(n: int) -> bool:
    while n > 1 and n % 3 == 0:
        n //= 3
    return n == 1


def validate(
    row: tuple[int, int, int, int, int],
    mutation: str,
) -> dict[str, bool]:
    d, m, dprime, mprime, g = row
    source_product = 3**d * m
    landing_product = mprime << (dprime + g)
    carry = (1 << g) - 1
    claimed_carry = -carry if mutation == "carry-minus" else carry
    h = gcd(m, mprime)
    a, b = m // h, mprime // h
    return {
        "identity_0_1": landing_product == source_product + claimed_carry,
        "positive_sign_site": landing_product > source_product,
        "carry_smaller_than_source": carry < source_product,
        "g_is_exact_valuation": v2(source_product - 1) == g,
        "bit_identity_0_3": source_product
        == (mprime - 1) * (1 << (dprime + g))
        + ((1 << dprime) - 1) * (1 << g)
        + 1,
        "run_bound": bit_runs(source_product) <= mprime.bit_length() - 1 + 4,
        "gcd_reduction": carry % h == 0 and gcd(a, b) == 1,
    }


def backward_rows(max_dprime: int, max_landing_m: int, max_g: int):
    """Enumerate from landing data, never from a forward orbit."""

    for dprime in range(1, max_dprime + 1):
        for mprime in range(1, max_landing_m + 1, 2):
            for g in range(1, max_g + 1):
                source_product = (
                    (mprime << (dprime + g)) - ((1 << g) - 1)
                )
                for d in range(1, v3(source_product) + 1):
                    m = source_product // 3**d
                    if m % 2:
                        yield d, m, dprime, mprime, g


def saturation_rows(max_n: int):
    """Reconstruct a hop algebraically from each standing boundary source."""

    for n in range(4, max_n + 1):
        for offset in (1, 3, 5):
            source = 2**n - offset
            d = v2(source + 1)
            m = (source + 1) >> d
            source_product = 3**d * m
            g = v2(source_product - 1)
            landing_product = source_product + (1 << g) - 1
            if landing_product % (1 << g):
                raise AssertionError((n, offset, "g division"))
            after_gap = landing_product >> g
            dprime = v2(after_gap)
            mprime = after_gap >> dprime
            if dprime < 1 or mprime % 2 == 0:
                raise AssertionError((n, offset, dprime, mprime))
            yield n, offset, (d, m, dprime, mprime, g)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-dprime", type=int, default=8)
    parser.add_argument("--max-landing-m", type=int, default=63)
    parser.add_argument("--max-g", type=int, default=12)
    parser.add_argument("--saturation-max-n", type=int, default=256)
    parser.add_argument(
        "--mutation", choices=("none", "carry-minus"), default="none"
    )
    args = parser.parse_args()
    if (
        args.max_dprime < 1
        or args.max_landing_m < 1
        or args.max_g < 1
        or args.saturation_max_n < 4
    ):
        parser.error("all bounds must be positive; saturation-max-n >= 4")
    return args


def main() -> int:
    args = parse_args()
    inverse = list(
        backward_rows(args.max_dprime, args.max_landing_m, args.max_g)
    )
    boundary = list(saturation_rows(args.saturation_max_n))
    failures: list[tuple[str, object, str]] = []
    face_counts = {"equal": 0, "unequal": 0, "dependent": 0, "independent": 0}

    for label, row in [
        *((f"saturation(N={n},offset={offset})", row) for n, offset, row in boundary),
        *((f"inverse#{index}", row) for index, row in enumerate(inverse)),
    ]:
        d, m, dprime, mprime, g = row
        face_counts["equal" if m == mprime else "unequal"] += 1
        face_counts["dependent" if is_power_of_three(m) else "independent"] += 1
        for check, passed in validate(row, args.mutation).items():
            if not passed:
                failures.append((label, row, check))

    checks = {
        "nonempty_backward_domain": bool(inverse),
        "all_four_import_faces_hit": all(face_counts.values()),
        "all_three_saturation_offsets_present": all(
            any(offset == wanted for _, offset, _ in boundary)
            for wanted in (1, 3, 5)
        ),
        "saturation_max_n_reached": any(
            n == args.saturation_max_n for n, _, _ in boundary
        ),
        "all_hop_checks": not failures,
    }
    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}  {name}")
    print(
        f"COUNTS inverse={len(inverse)} saturation={len(boundary)} "
        f"faces={face_counts}"
    )
    if failures:
        label, row, check = failures[0]
        print(f"FIRST_FAIL input={label} tuple={row} check={check}")
    print(
        "SUMMARY arithmetic=int generation=backward-landing-plus-source-bank "
        f"mutation={args.mutation}"
    )
    passed = all(checks.values())
    print("RESULT", "PASS" if passed else "FAIL")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
