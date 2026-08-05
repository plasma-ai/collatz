# 3.14
"""Independent, refutation-first audit of the 3.14 transport claims.

This implementation does not import the primary checker.  It constructs
prefix endpoints by direct T-iteration, rather than by the inverse-cylinder
formula.  Output directory is an optional positional argument.
"""

from __future__ import annotations

import argparse
import json
import platform
from fractions import Fraction
from pathlib import Path


def shortcut(x: int) -> int:
    if x % 2:
        return (3 * x + 1) // 2
    return x // 2


def valuation_two(x: int) -> int:
    assert x > 0
    exponent = 0
    while x % 2 == 0:
        x //= 2
        exponent += 1
    return exponent


def iterate(x: int, count: int) -> int:
    for _ in range(count):
        x = shortcut(x)
    return x


def parity_prefix(x: int, count: int) -> list[int]:
    result = []
    for _ in range(count):
        result.append(x % 2)
        x = shortcut(x)
    return result


def block_carry(bits: list[int]) -> int:
    # Closed sum, deliberately different from the primary checker's recurrence.
    total_ones = sum(bits)
    answer = 0
    ones_seen = 0
    for j, bit in enumerate(bits):
        if bit:
            ones_seen += 1
            answer += (1 << j) * 3 ** (total_ones - ones_seen)
    return answer


def near_14_over_41(conductor: int, depth: int) -> bool:
    if conductor <= (1 << depth):
        return False
    boundary = 55 * depth
    lower_bits = 41 * (conductor.bit_length() - 1)
    upper_bits = 41 * conductor.bit_length()
    if lower_bits >= boundary:
        return False
    if upper_bits <= boundary:
        return True
    return conductor**41 < (1 << boundary)


def direct_prefix_audit() -> dict[str, int]:
    checks = 0
    q_positive = 0
    omitted_q_failures = 0
    dropped_sign_failures = 0

    width = 12
    for full_residue in range(1 << width):
        full_word = parity_prefix(full_residue, width)
        for n in range(1, width - 1):
            r_n = full_residue % (1 << n)
            z_n = iterate(r_n, n)
            o_n = sum(full_word[:n])
            g_n = 3**o_n
            assert 0 <= z_n < g_n
            for h in range(1, width - n + 1):
                r_later = full_residue % (1 << (n + h))
                z_later = iterate(r_later, n + h)
                q = (r_later - r_n) >> n
                local = full_word[n : n + h]
                o = sum(local)
                b = block_carry(local)
                lhs = (1 << h) * z_later
                rhs = 3**o * z_n + b + 3**o * g_n * q
                assert lhs == rhs
                checks += 1
                if q:
                    q_positive += 1
                    omitted_q_failures += lhs != 3**o * z_n + b
                if b:
                    dropped_sign_failures += (
                        lhs != 3**o * z_n + 3**o * g_n * q
                    )

    assert q_positive == omitted_q_failures
    assert dropped_sign_failures > 0
    return {
        "direct_T_prefix_transports": checks,
        "positive_lift_quotients": q_positive,
        "omitted_q_term_failures": omitted_q_failures,
        "dropped_local_carry_failures": dropped_sign_failures,
    }


def direct_orbit_audit() -> dict[str, int]:
    anchors_seen = 0
    near_seen = 0
    two_near_counterexamples = 0
    hop_checks = 0
    headroom_checks = 0
    mutated_sign_failures = 0

    for seed in range(1, 10001):
        x = seed
        conductor = 1
        odd_count = 0
        prior_depth = 0
        records: list[tuple[int, int, int, int, int]] = []
        # tuple: time, x, depth, conductor, odd_count
        for time in range(300):
            depth = valuation_two(x + 1) if x % 2 else 0
            if depth and (time == 0 or prior_depth == 0):
                if time >= seed.bit_length():
                    assert x + 1 < conductor
                    records.append((time, x, depth, conductor, odd_count))
            prior_depth = depth
            bit = x % 2
            if bit:
                conductor *= 3
                odd_count += 1
            x = shortcut(x)

        anchors_seen += len(records)
        near_positions = [
            k
            for k, (_, _, depth, g_conductor, _) in enumerate(records)
            if near_14_over_41(g_conductor, depth)
        ]
        near_seen += len(near_positions)
        if len(near_positions) >= 2:
            two_near_counterexamples += 1

        for a, b in zip(records, records[1:]):
            time, x0, d, g0, _ = a
            next_time, x1, d1, g1_conductor, _ = b
            gap = next_time - time - d
            # The records are consecutive after the tape boundary.
            assert gap >= 1
            m = (x0 + 1) >> d
            m1 = (x1 + 1) >> d1
            lhs = m1 * (1 << (d1 + gap))
            rhs = 3**d * m + (1 << gap) - 1
            assert lhs == rhs
            hop_checks += 1
            mutated_sign_failures += lhs != 3**d * m

            actual_ratio = Fraction(g1_conductor, x1 + 1) / Fraction(
                g0, x0 + 1
            )
            expected_ratio = Fraction(
                (1 << (d + gap)) * 3**d * m,
                3**d * m + (1 << gap) - 1,
            )
            assert actual_ratio == expected_ratio
            assert (1 << (d + gap - 1)) < actual_ratio < (1 << (d + gap))
            headroom_checks += 1

    assert two_near_counterexamples == 0
    assert mutated_sign_failures == hop_checks
    return {
        "direct_post_tape_anchors": anchors_seen,
        "direct_near_critical_anchors": near_seen,
        "seeds_with_two_near_critical_anchors": two_near_counterexamples,
        "direct_anchor_hops": hop_checks,
        "direct_headroom_checks": headroom_checks,
        "dropped_2g_minus_1_failures": mutated_sign_failures,
    }


def universal_coefficient_audit() -> dict[str, str]:
    # The proof's two incompatible bounds are
    # d_j > (41/14)(h-p) and d_j < (120/41)(h-p).
    lower = Fraction(41, 14)
    upper = Fraction(120, 41)
    assert lower > upper
    assert lower - upper == Fraction(1, 574)
    assert 3**41 < 2**65
    # Surviving-face L328 comparison; the exact decision behind
    # 79/50 < log2(3) is the lower bracket 2^79 < 3^50.
    assert 2**79 < 3**50
    fixed_gap = Fraction(14, 55) * Fraction(79, 50)
    assert fixed_gap == Fraction(553, 1375)
    assert fixed_gap > Fraction(1, 360)
    return {
        "lower_depth_coefficient": "41/14",
        "upper_depth_coefficient": "120/41",
        "strict_coefficient_gap": "1/574",
        "certified_log2_3_upper": "3^41 < 2^65",
        "certified_log2_3_lower": "2^79 < 3^50",
        "surviving_L328_gap": "553/1375 > 1/360",
    }


# Exact-count pins for every displayed result (the staged exact-count gate
# of routes/deficit_correlation_closure's pd_horizon_check.py): any drift
# between a computed section and its pin fails the run before status PASS,
# so a false printed count or certificate value cannot stay green.
EXPECTED_RESULTS: dict[str, dict[str, object]] = {
    "prefix": {
        "direct_T_prefix_transports": 266240,
        "positive_lift_quotients": 227326,
        "omitted_q_term_failures": 227326,
        "dropped_local_carry_failures": 227326,
    },
    "orbits": {
        "direct_post_tape_anchors": 1325462,
        "direct_near_critical_anchors": 113,
        "seeds_with_two_near_critical_anchors": 0,
        "direct_anchor_hops": 1315462,
        "direct_headroom_checks": 1315462,
        "dropped_2g_minus_1_failures": 1315462,
    },
    "coefficient_certificate": {
        "lower_depth_coefficient": "41/14",
        "upper_depth_coefficient": "120/41",
        "strict_coefficient_gap": "1/574",
        "certified_log2_3_upper": "3^41 < 2^65",
        "certified_log2_3_lower": "2^79 < 3^50",
        "surviving_L328_gap": "553/1375 > 1/360",
    },
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().parent / "output" / "independent",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    result = {
        "stamp": "3.14",
        "implementation": "direct T iteration; no primary-checker import",
        "arithmetic": "exact integers and fractions; no floating point",
        "python": platform.python_version(),
        "prefix": direct_prefix_audit(),
        "orbits": direct_orbit_audit(),
        "coefficient_certificate": universal_coefficient_audit(),
        "scope": (
            "Independent finite audit and exact coefficient certificate, "
            "with every displayed result pinned to its exact value; "
            "not a substitute for auditing the universal written proof."
        ),
    }
    for section, expected in EXPECTED_RESULTS.items():
        assert result[section] == expected, (
            f"exact-count pin failed for {section}: "
            f"expected {expected}, got {result[section]}"
        )
    result["status"] = "PASS"
    destination = args.output_dir / "independent_transport_audit.json"
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    print(f"WROTE {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
