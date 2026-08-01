#!/usr/bin/env python3
"""Structurally disjoint exact reproduction for CARRYSTRIP.

The author's primary checker builds inverse-cylinder arrays and carry
recurrences.  Its independent checker advances one T step at a time.  This
oracle instead advances from maximal odd-run start to maximal odd-run start
with one exact block jump.  No author module is imported.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 needs a positive integer")
    return (n & -n).bit_length() - 1


def block_records(seed: int, clock_limit: int) -> list[dict[str, int]]:
    """Generate odd-run starts by block jumps, never by one-step T."""
    if seed <= 0 or clock_limit <= 0:
        raise ValueError("positive seed and clock limit required")
    x = seed
    time = 0
    odd_count = 0
    if x % 2 == 0:
        gap = v2(x)
        x >>= gap
        time += gap

    records: list[dict[str, int]] = []
    while time < clock_limit:
        depth = v2(x + 1)
        m = (x + 1) >> depth
        if not (x & 1 and m & 1 and depth >= 1):
            raise AssertionError("block state is not an odd-run start")
        conductor = 3**odd_count
        records.append(
            {
                "time": time,
                "x": x,
                "O": odd_count,
                "G": conductor,
                "d": depth,
                "m": m,
            }
        )

        # Exact maximal-odd-run evaluation.  If x+1=2^d m, then after d
        # odd shortcut steps the value is 3^d m-1, necessarily even.
        run_exit = 3**depth * m - 1
        even_gap = v2(run_exit)
        if even_gap < 1:
            raise AssertionError("maximal odd run did not end in an even value")
        next_x = run_exit >> even_gap

        next_depth = v2(next_x + 1)
        next_m = (next_x + 1) >> next_depth
        lhs = next_m * (1 << (next_depth + even_gap))
        rhs = 3**depth * m + (1 << even_gap) - 1
        if lhs != rhs:
            raise AssertionError("anchor identity (A) failed")
        records[-1]["g"] = even_gap
        records[-1]["next_d"] = next_depth
        records[-1]["next_m"] = next_m

        x = next_x
        time += depth + even_gap
        odd_count += depth
    return records


def near_strip(record: dict[str, int]) -> bool:
    return record["G"] ** 41 < (1 << (55 * record["d"]))


def audit_seed(seed: int, clock_limit: int) -> dict[str, int | bool]:
    records = block_records(seed, clock_limit)
    post = [r for r in records if r["time"] >= seed.bit_length()]
    near = [r for r in post if near_strip(r)]
    h_checks = 0
    hstar_checks = 0
    dropped_term_failures = 0

    for left, right in zip(post, post[1:]):
        if right["time"] != left["time"] + left["d"] + left["g"]:
            raise AssertionError("block records ceased to be consecutive")
        if not (left["x"] + 1 < left["G"]):
            raise AssertionError("post-tape endpoint bound failed")
        k_left = Fraction(left["G"], left["x"] + 1)
        k_right = Fraction(right["G"], right["x"] + 1)
        ratio = k_right / k_left
        hop_clock = right["time"] - left["time"]
        predicted = Fraction(
            (1 << hop_clock) * 3 ** left["d"] * left["m"],
            3 ** left["d"] * left["m"] + (1 << left["g"]) - 1,
        )
        if ratio != predicted:
            raise AssertionError("headroom identity (H) failed")
        if not (Fraction(1 << (hop_clock - 1), 1) < ratio < (1 << hop_clock)):
            raise AssertionError("one-hop strict headroom bracket failed")
        h_checks += 1

        lhs = right["m"] * (1 << (right["d"] + left["g"]))
        dropped_rhs = 3 ** left["d"] * left["m"]
        dropped_term_failures += lhs != dropped_rhs

    for i in range(len(post)):
        for hops in range(1, 9):
            j = i + hops
            if j >= len(post):
                break
            left, right = post[i], post[j]
            ratio = Fraction(right["G"], right["x"] + 1) / Fraction(
                left["G"], left["x"] + 1
            )
            elapsed = right["time"] - left["time"]
            if not ((1 << (elapsed - hops)) < ratio < (1 << elapsed)):
                raise AssertionError("multi-hop headroom bracket (H*) failed")
            hstar_checks += 1

    if len(near) > 1:
        raise AssertionError(
            f"finite strip counterexample seed={seed}: "
            f"{[(r['time'], r['O'], r['d']) for r in near]}"
        )
    return {
        "post_anchors": len(post),
        "near_anchors": len(near),
        "h_checks": h_checks,
        "hstar_checks": hstar_checks,
        "dropped_term_failures": dropped_term_failures,
        "near_witness_49": bool(
            seed == 49
            and any(
                r["time"] == 6 and r["O"] == 2 and r["d"] == 3
                for r in near
            )
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--accept-dropped-term", action="store_true")
    args = parser.parse_args()

    totals = {
        "post_anchors": 0,
        "near_anchors": 0,
        "h_checks": 0,
        "hstar_checks": 0,
        "dropped_term_failures": 0,
    }
    witness_49 = False
    for seed in range(1, 6001):
        result = audit_seed(seed, 220)
        for key in totals:
            totals[key] += int(result[key])
        witness_49 = witness_49 or bool(result["near_witness_49"])

    saturation: list[dict[str, int | str]] = []
    for exponent in (96, 128):
        for offset in (1, 3, 5):
            seed = (1 << exponent) - offset
            result = audit_seed(seed, 512)
            saturation.append(
                {
                    "family": f"2^{exponent}-{offset}",
                    "post_anchors": int(result["post_anchors"]),
                    "near_anchors": int(result["near_anchors"]),
                    "h_checks": int(result["h_checks"]),
                }
            )

    # Exact constants used by the repaired inequality chain.
    if not (3**41 < 2**65 and 2**79 < 3**50):
        raise AssertionError("exact logarithm brackets failed")
    if Fraction(41, 14) - Fraction(120, 41) != Fraction(1, 574):
        raise AssertionError("coefficient gap failed")
    if not (Fraction(553, 1375) > Fraction(1, 360)):
        raise AssertionError("L328 rational comparison failed")
    if not witness_49:
        raise AssertionError("seed-49 exceptional-strip witness was not found")

    if args.accept_dropped_term:
        # This is the named failing input: it asks the false dropped-sign
        # identity to survive every actual hop.
        if totals["dropped_term_failures"]:
            print(
                "CONTROL_REJECTED: dropping (2^g-1) failed on "
                f"{totals['dropped_term_failures']} hops"
            )
            return 1

    expected = {
        "post_anchors": 561988,
        "near_anchors": 73,
        "h_checks": 555988,
        "hstar_checks": 4279904,
        "dropped_term_failures": 555988,
    }
    if totals != expected:
        raise AssertionError(f"author-box exact counts differ: {totals} != {expected}")

    payload = {
        "arithmetic": "integers/Fractions only",
        "algorithm": "maximal-run block jumps; no carry arrays; no one-step T",
        "author_box": totals,
        "seed_49_exceptional_anchor": {"seed": 49, "time": 6, "O": 2, "d": 3},
        "saturation": saturation,
        "exact_certificates": {
            "3^41<2^65": True,
            "2^79<3^50": True,
            "41/14-120/41": "1/574",
            "553/1375>1/360": True,
        },
        "status": "PASS",
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

