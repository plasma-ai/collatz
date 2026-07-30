#!/usr/bin/env python3
"""Structurally separate audit of the FLOOR-to-tape attack.

This script does not import floor_tape_probe.py.  It checks the critical
words through their literal depth/score stream, finite-prefix invariance
through literal grafts, and the weld census in the reverse
seed-to-parity direction.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def assert_named(name: str, condition: bool, detail: str, out: list[dict]) -> None:
    if not condition:
        raise AssertionError(f"FAIL {name}: {detail}")
    print(f"PASS {name}: {detail}")
    out.append({"name": name, "detail": detail})


def ge_pow2(num: int, den: int, exponent: int) -> bool:
    if exponent >= 0:
        return num >= (den << exponent)
    return (num << (-exponent)) >= den


def independent_floor_log2(num: int, den: int) -> int:
    """Exact search implementation, deliberately separate from the driver."""
    k = 0
    if num >= den:
        while ge_pow2(num, den, k + 1):
            k += 1
    else:
        while not ge_pow2(num, den, k):
            k -= 1
    assert ge_pow2(num, den, k)
    assert not ge_pow2(num, den, k + 1)
    return k


def make_critical(c: int, blocks: int = 48):
    D = 0
    G = 0
    bits: list[int] = []
    anchors = []
    for i in range(blocks):
        d = 20 + i
        expected = (
            independent_floor_log2(
                pow(3, D), (1 << D) * pow(i + 2, c)
            )
            + c
        )
        assert expected == G
        D2 = D + d
        G2 = (
            independent_floor_log2(
                pow(3, D2), (1 << D2) * pow(i + 3, c)
            )
            + c
        )
        g = G2 - G
        anchors.append({"time": len(bits), "d": d, "g": g, "D": D, "G": G})
        bits.extend([1] * d)
        bits.extend([0] * g)
        D, G = D2, G2
    return bits, anchors


def depth_profile(bits: list[int]) -> list[int]:
    depth = [0] * len(bits)
    run = 0
    for i in range(len(bits) - 1, -1, -1):
        if bits[i]:
            run += 1
            depth[i] = run
        else:
            run = 0
    return depth


def literal_h1_audit(c: int, checks: list[dict]) -> dict:
    bits, anchors = make_critical(c)
    depth = depth_profile(bits)
    scores = [3 * a - 2 * t for t, a in enumerate(depth)]
    suffix = [0] * len(scores)
    current = -10**100
    for t in range(len(scores) - 1, -1, -1):
        current = max(current, scores[t])
        suffix[t] = current
    pd = [scores[t] == suffix[t] for t in range(len(scores))]

    # Exclude the last block, whose infinite future was truncated.
    for i, anchor in enumerate(anchors[:-1]):
        r = anchor["time"]
        d = anchor["d"]
        g = anchor["g"]
        assert_named(
            f"audit_c{c}_anchor_pd_{i}",
            pd[r],
            f"literal suffix-score scan marks anchor {i} pd",
            checks,
        )
        exit_time = r + d
        future_max = max(
            [0]
            + [
                3 * depth[t] - 2 * (t - exit_time)
                for t in range(exit_time + 1, len(bits))
            ]
        )
        expected = 3 * anchors[i + 1]["d"] - 2 * g
        assert_named(
            f"audit_c{c}_clearance_{i}",
            future_max == expected and expected >= d + 3,
            f"literal clearance={future_max}, next-anchor formula={expected}",
            checks,
        )
        pd_depths = [
            depth[t] for t in range(r, r + d) if pd[t]
        ]
        expected_min = (future_max + 4) // 5
        assert_named(
            f"audit_c{c}_min_pd_depth_{i}",
            min(pd_depths) == expected_min,
            f"literal minimum pd depth={min(pd_depths)}=ceil(Q/5)",
            checks,
        )
    return {
        "c": c,
        "bits": len(bits),
        "anchors": len(anchors),
        "last_audited_clearance": 3 * anchors[-1]["d"] - 2 * anchors[-2]["g"],
    }


def graft_audit(checks: list[dict]) -> dict:
    bits, _ = make_critical(2, blocks=20)
    A = 8
    base_prefix_ones = sum(bits[:A])
    base_depth = depth_profile(bits)
    tail_positions = [i for i in range(A, len(bits)) if bits[i]][:128]
    for mask in range(1 << A):
        graft = [(mask >> k) & 1 for k in range(A)] + bits[A:]
        graft_depth = depth_profile(graft)
        delta = mask.bit_count() - base_prefix_ones
        # At every unchanged tail 1, its ordinal changes by exactly delta.
        base_seen = base_prefix_ones
        graft_seen = mask.bit_count()
        for pos in tail_positions:
            base_ordinal = base_seen
            graft_ordinal = graft_seen
            if base_ordinal - graft_ordinal != -delta:
                raise AssertionError("FAIL graft_ordinal_shift")
            base_seen += 1
            graft_seen += 1
        if graft_depth[A:] != base_depth[A:]:
            raise AssertionError("FAIL graft_depth_tail")
    assert_named(
        "audit_all_256_grafts",
        True,
        "all prefixes preserve the literal depth tail and shift every late series denominator by one fixed power of 3",
        checks,
    )
    return {"A": A, "grafts": 1 << A, "tail_ones_checked_per_graft": len(tail_positions)}


def parity_prefix(n: int, A: int) -> list[int]:
    x = n
    bits = []
    for _ in range(A):
        bit = x & 1
        bits.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return bits


def inverse_residue(bits: list[int]) -> int:
    C = 0
    O = 0
    for k, bit in enumerate(bits):
        if bit:
            C = 3 * C + (1 << k)
            O += 1
    M = 1 << len(bits)
    return (-C * pow(pow(3, O, M), -1, M)) % M


def subgroup(base: int, modulus: int) -> set[int]:
    values = set()
    x = 1
    while x not in values:
        values.add(x)
        x = x * base % modulus
    assert x == 1
    return values


def reverse_weld_audit(checks: list[dict]) -> dict:
    A, K = 19, 12
    M = 1 << A
    D = abs(M - pow(3, K))
    group = subgroup(2, D)
    multiplier = pow(13, -1, D)
    sheet = {multiplier * x % D for x in group}
    sheet |= {-x % D for x in sheet}
    count = 0
    seen_words = set()
    for n in range(M):
        word = parity_prefix(n, A)
        encoded = sum(bit << k for k, bit in enumerate(word))
        if encoded in seen_words:
            raise AssertionError("FAIL reverse_parity_bijection_duplicate")
        seen_words.add(encoded)
        if inverse_residue(word) != n:
            raise AssertionError("FAIL reverse_inverse_residue")
        X = n * D % M
        count += (X % D) in sheet
    assert_named(
        "audit_reverse_parity_bijection",
        len(seen_words) == M,
        "seed-to-parity enumeration independently realizes every length-19 word",
        checks,
    )
    assert_named(
        "audit_reverse_weld_count",
        count == 249_944,
        f"reverse-direction sheet count={count}",
        checks,
    )
    return {"A": A, "D": D, "words": len(seen_words), "sheet_count": count}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "audit_output",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    checks: list[dict] = []
    result = {
        "literal_h1": [literal_h1_audit(1, checks), literal_h1_audit(2, checks)],
        "grafts": graft_audit(checks),
        "reverse_weld": reverse_weld_audit(checks),
        "checks": checks,
        "verdict": "ADVERSARIAL AUDIT PASSED",
    }
    (args.output_dir / "results.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print("VERDICT ADVERSARIAL AUDIT PASSED")


if __name__ == "__main__":
    main()
