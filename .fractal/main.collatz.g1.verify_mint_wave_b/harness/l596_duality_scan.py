#!/usr/bin/env python3
"""Structurally disjoint attack on L596's coset/address duality.

The author uses pow(..., -1, modulus) and pointwise orbit enumeration.  This
verifier generates M_n(k) by an exact quotient recurrence, finds R2 by forward
candidate scan, and exhausts a rectangular (d,m) anchor-coordinate grid.  It
also exhibits the disjoint L561(e) quantifier face rather than transporting
through it.
"""

from __future__ import annotations

import argparse

from l594_common import (
    SKELETON_EXPONENTS,
    SKELETON_OFFSETS,
    jump_anchor,
    validate_hop,
    v2,
)


def m_sequence(n: int, k_max: int) -> list[int]:
    """Generate M_n(k) without a modular inverse."""
    modulus = 3**n
    current = (modulus + 1) // 2  # least representative of 2^{-1}
    out = [current]
    for _ in range(k_max):
        lifts = [
            current + j * modulus
            for j in range(8)
            if (current + j * modulus) % 8 == 0
        ]
        if len(lifts) != 1:
            raise AssertionError(("quotient recurrence", n, current, lifts))
        current = lifts[0] // 8
        if not (1 <= current < modulus):
            raise AssertionError(("representative range", n, current))
        out.append(current)
    return out


def forward_r2(d: int, g: int, dp: int, scan_max: int) -> int:
    """Find the least positive representative by forward scan."""
    modulus = 2 ** (dp + g)
    for mantissa in range(1, min(scan_max, modulus - 1) + 1):
        if (3**d * mantissa + (2**g - 1)) % modulus == 0:
            return mantissa
    raise RuntimeError(
        f"R2 scan cap {scan_max} missed (d,g,dp)=({d},{g},{dp})"
    )


def skeleton_check(max_hops: int) -> tuple[int, int, int]:
    seeds = [
        2**exponent - offset
        for exponent in SKELETON_EXPONENTS
        for offset in SKELETON_OFFSETS
    ]
    hops = gap1 = 0
    for seed in seeds:
        x = seed
        for _ in range(max_hops):
            if x == 1:
                break
            hop = jump_anchor(x)
            errors = validate_hop(hop)
            if errors:
                raise AssertionError((seed, hop, errors))
            plus_exact = (
                hop.m % 2**hop.g
                == pow(3**hop.d, -1, 2**hop.g)
            )
            if not plus_exact:
                raise AssertionError(("plus", seed, hop))
            if hop.g == 1:
                gap1 += 1
                if v2(3**hop.d * hop.m + 1) != hop.dp + 1:
                    raise AssertionError(("minus", seed, hop))
            hops += 1
            x = hop.target
    return len(seeds), hops, gap1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--depth-max", type=int, default=32)
    parser.add_argument("--mantissa-max", type=int, default=4095)
    parser.add_argument("--skeleton-hops", type=int, default=64)
    parser.add_argument("--r2-scan-max", type=int, default=8192)
    parser.add_argument(
        "--require-all-l561",
        action="store_true",
        help="negative control: delete the disjoint-domain fence",
    )
    args = parser.parse_args()
    if min(
        args.depth_max,
        args.mantissa_max,
        args.skeleton_hops,
        args.r2_scan_max,
    ) < 1:
        raise SystemExit("invalid bounded domain")

    failures: list[object] = []

    seq6 = m_sequence(6, 4)
    seq16 = m_sequence(16, 9)
    m_events = (
        seq6[4] == 59
        and min(seq6) == 59
        and seq6.count(59) == 1
        and seq16[9] == 1_768_513
    )
    if not m_events:
        failures.append(("M_events", seq6, seq16[-1]))
    print(
        f"{'PASS' if m_events else 'FAIL'}  quotient_recurrence_M_events"
        f" M6_segment={seq6} M16_9={seq16[9]}"
    )

    r2 = forward_r2(6, 1, 12, args.r2_scan_max)
    r2_ok = r2 == 663
    if not r2_ok:
        failures.append(("R2", r2))
    print(
        f"{'PASS' if r2_ok else 'FAIL'}  forward_R2"
        f" got={r2} expected=663 scan_max={args.r2_scan_max}"
    )

    identities_ok = (
        2**13 * seq6[4] == 1 + 3**6 * 663
        and 2**28 * seq16[9] == 1 + 3**16 * 11_028_287
    )
    if not identities_ok:
        failures.append("realizer_identities")
    print(
        f"{'PASS' if identities_ok else 'FAIL'}  shared_realizers"
    )

    checked = gap1 = l561_face = outside_l561_face = 0
    first_outside: tuple[int, ...] | None = None
    grid_failures: list[object] = []
    for d in range(1, args.depth_max + 1):
        power3 = 3**d
        for m in range(1, args.mantissa_max + 1, 2):
            even_exit = power3 * m - 1
            g = v2(even_exit)
            target = even_exit >> g
            dp = v2(target + 1)
            mp = (target + 1) >> dp
            checked += 1

            plus_ok = (
                m % 2**g == pow(power3, -1, 2**g)
                and m % 2 ** (g + 1)
                != pow(power3, -1, 2 ** (g + 1))
            )
            if not plus_ok and len(grid_failures) < 20:
                grid_failures.append(("plus", d, m, g, dp, mp))

            if g != 1:
                continue
            gap1 += 1
            minus_ok = (
                m % 2 ** (dp + 1)
                == (-pow(power3, -1, 2 ** (dp + 1)))
                % 2 ** (dp + 1)
                and v2(power3 * m + 1) == dp + 1
            )
            if not minus_ok and len(grid_failures) < 20:
                grid_failures.append(("minus", d, m, g, dp, mp))

            # L561(e) has n>=2 and e=3k+1, so only d>=2 and d'=3k
            # lie in its stated k-domain.
            if d >= 2 and dp % 3 == 0:
                l561_face += 1
                k = dp // 3
                if mp < power3 and m_sequence(d, k)[k] != mp:
                    grid_failures.append(
                        ("L561_representative", d, m, dp, mp, k)
                    )
            else:
                outside_l561_face += 1
                first_outside = first_outside or (d, m, g, dp, mp)

    if args.require_all_l561 and first_outside is not None:
        grid_failures.append(("fence_deleted", first_outside))
    grid_ok = not grid_failures
    if not grid_ok:
        failures.extend(grid_failures)
    print(
        f"{'PASS' if grid_ok else 'FAIL'}  algebraic_two_sign_grid"
        f" checked={checked} gap1={gap1} l561_face={l561_face}"
        f" outside_l561_face={outside_l561_face}"
        f" first_outside={first_outside}"
        f" failures={grid_failures[:2]}"
    )

    sk_seeds, sk_hops, sk_gap1 = skeleton_check(args.skeleton_hops)
    print(
        "PASS  saturation_skeletons"
        f" seeds={sk_seeds} checked_hops={sk_hops} gap1={sk_gap1}"
        " exponents=64,128,256,1024 offsets=1,3,5"
    )
    print(
        "arithmetic=integers_only;"
        " generation=quotient_recurrence+forward_scan+anchor_grid"
    )
    ok = not failures
    print("RESULT", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
