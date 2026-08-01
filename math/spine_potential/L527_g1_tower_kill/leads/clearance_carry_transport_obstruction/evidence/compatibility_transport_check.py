# 3.14
"""Exact checks for the carry--clearance compatibility transport.

Usage:
    python3 compatibility_transport_check.py [OUTPUT_DIR]

Only Python's standard library and exact integer/rational arithmetic are used.
The output directory defaults to ``output`` beside this script.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
from fractions import Fraction
from pathlib import Path


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def local_carry(word: list[int]) -> int:
    carry = 0
    for j, bit in enumerate(word):
        carry = (3 if bit else 1) * carry + (bit << j)
    return carry


def prefix_arrays(seed: int, steps: int) -> dict[str, list[int]]:
    xs = [seed]
    word: list[int] = []
    odd_count = [0]
    conductors = [1]
    carries = [0]
    residues = [0]
    endpoints = [0]
    for n in range(steps):
        x = xs[-1]
        bit = x & 1
        word.append(bit)
        carries.append((3 if bit else 1) * carries[-1] + bit * (1 << n))
        odd_count.append(odd_count[-1] + bit)
        conductors.append(conductors[-1] * (3 if bit else 1))
        modulus = 1 << (n + 1)
        g = conductors[-1]
        r = (-carries[-1] * pow(g, -1, modulus)) % modulus
        z = (g * r + carries[-1]) // modulus
        assert 0 <= z < g
        residues.append(r)
        endpoints.append(z)
        xs.append(T(x))
    return {
        "x": xs,
        "word": word,
        "O": odd_count,
        "G": conductors,
        "C": carries,
        "R": residues,
        "z": endpoints,
    }


def is_near_critical(g_conductor: int, depth: int) -> bool:
    # Exact form 2^d <= G and G^41 < 2^(55d), i.e. epsilon = 14/41.
    if (1 << depth) > g_conductor:
        return False
    threshold = 55 * depth
    low = 41 * (g_conductor.bit_length() - 1)
    high = 41 * g_conductor.bit_length()
    if low >= threshold:
        return False
    if high <= threshold:
        return True
    return g_conductor**41 < (1 << threshold)


def anchors(data: dict[str, list[int]]) -> list[int]:
    xs = data["x"]
    out: list[int] = []
    previous_depth = 0
    for n, x in enumerate(xs[:-1]):
        depth = v2(x + 1) if x & 1 else 0
        if depth and (n == 0 or previous_depth == 0):
            out.append(n)
        previous_depth = depth
    return out


def check_general_transport() -> dict[str, int]:
    cases = 0
    positive_q = 0
    omit_q_mutation_fires = 0
    drop_injection_mutation_fires = 0
    carry_recursion_mutation_fires = 0
    canonical_checks = 0

    for seed in range(1, 401):
        data = prefix_arrays(seed, 72)
        for n in range(1, 60):
            # The endpoint formula z_N = (G_N R_N + C_N)/2^N.
            assert (
                data["z"][n]
                == (data["G"][n] * data["R"][n] + data["C"][n]) // (1 << n)
            )
            canonical_checks += 1

            bit = data["word"][n]
            mutated_next = (3 if bit else 1) * data["C"][n]
            if mutated_next != data["C"][n + 1]:
                carry_recursion_mutation_fires += 1

            for h in range(1, min(12, 72 - n) + 1):
                word = data["word"][n : n + h]
                o = sum(word)
                b = local_carry(word)
                delta_r = data["R"][n + h] - data["R"][n]
                assert delta_r % (1 << n) == 0
                q = delta_r >> n
                assert 0 <= q < (1 << h)
                lhs = (1 << h) * data["z"][n + h]
                rhs = (
                    (3**o) * data["z"][n]
                    + b
                    + (3**o) * data["G"][n] * q
                )
                assert lhs == rhs
                cases += 1

                if q:
                    positive_q += 1
                    if lhs != (3**o) * data["z"][n] + b:
                        omit_q_mutation_fires += 1
                if b:
                    if lhs != (
                        (3**o) * data["z"][n]
                        + (3**o) * data["G"][n] * q
                    ):
                        drop_injection_mutation_fires += 1

    assert positive_q > 0
    assert omit_q_mutation_fires == positive_q
    assert drop_injection_mutation_fires > 0
    assert carry_recursion_mutation_fires > 0
    return {
        "transport_cases": cases,
        "canonical_endpoint_checks": canonical_checks,
        "positive_q_cases": positive_q,
        "omit_q_term_mutation_fires": omit_q_mutation_fires,
        "drop_omega_2N_injection_mutation_fires": drop_injection_mutation_fires,
        "one_step_dropped_injection_mutation_fires": carry_recursion_mutation_fires,
    }


def check_anchor_demand_transport() -> dict[str, int]:
    demand_pairs = 0
    zero_wrap_pairs = 0
    positive_wrap_pairs = 0
    omitted_wrap_mutation_fires = 0
    dropped_mersenne_sign_mutation_fires = 0

    for seed in range(1, 2001):
        data = prefix_arrays(seed, 100)
        aa = anchors(data)
        for r, rp in zip(aa, aa[1:]):
            if r == 0 or rp >= len(data["z"]):
                continue
            x, xp = data["x"][r], data["x"][rp]
            d, dp = v2(x + 1), v2(xp + 1)
            g = rp - r - d
            z, zp = data["z"][r], data["z"][rp]
            if v2(z + 1) != d or v2(zp + 1) != dp:
                continue
            delta_r = data["R"][rp] - data["R"][r]
            assert delta_r % (1 << r) == 0
            q = delta_r >> r
            assert q % (1 << d) == 0
            ell = q >> d
            assert 0 <= ell < (1 << g)
            m, mp = (z + 1) >> d, (zp + 1) >> dp
            assert m & 1 and mp & 1
            lhs = mp * (1 << (dp + g))
            core = 3**d * m + (1 << g) - 1
            wrap = 3**d * data["G"][r] * ell
            assert lhs == core + wrap
            demand_pairs += 1
            if ell:
                positive_wrap_pairs += 1
                omitted_wrap_mutation_fires += lhs != core
            else:
                zero_wrap_pairs += 1
            dropped_mersenne_sign_mutation_fires += (
                lhs != 3**d * m + wrap
            )

    assert demand_pairs > 0
    assert positive_wrap_pairs > 0
    assert omitted_wrap_mutation_fires == positive_wrap_pairs
    assert dropped_mersenne_sign_mutation_fires == demand_pairs
    return {
        "demand_to_demand_anchor_pairs": demand_pairs,
        "zero_wrap_pairs": zero_wrap_pairs,
        "positive_wrap_pairs": positive_wrap_pairs,
        "omit_positive_wrap_mutation_fires": omitted_wrap_mutation_fires,
        "drop_2g_minus_1_mutation_fires": dropped_mersenne_sign_mutation_fires,
    }


def check_real_orbit_anchor_transport() -> dict[str, int]:
    hop_cases = 0
    composed_pair_cases = 0
    post_tape_anchors = 0
    near_critical_anchors = 0
    seeds_with_one_near_critical = 0
    theorem_u_drop_sign_mutation_fires = 0
    exact_headroom_checks = 0

    for seed in range(1, 6001):
        data = prefix_arrays(seed, 220)
        aa = [
            r
            for r in anchors(data)
            if r >= seed.bit_length() and r + 1 < len(data["x"])
        ]
        post_tape_anchors += len(aa)
        near = []

        for r in aa:
            x = data["x"][r]
            d = v2(x + 1)
            g_conductor = data["G"][r]
            # After tape exhaustion R_r is the seed and z_r is the actual orbit.
            assert data["R"][r] == seed
            assert data["z"][r] == x
            assert (1 << d) < g_conductor
            if is_near_critical(g_conductor, d):
                near.append(r)
        assert len(near) <= 1
        near_critical_anchors += len(near)
        seeds_with_one_near_critical += bool(near)

        for idx in range(len(aa) - 1):
            r, rp = aa[idx], aa[idx + 1]
            # The filtered list may skip a pre-tape anchor only at its beginning;
            # require literal consecutiveness in the full anchor list here.
            all_a = anchors(data)
            pos = all_a.index(r)
            if pos + 1 >= len(all_a) or all_a[pos + 1] != rp:
                continue

            x, xp = data["x"][r], data["x"][rp]
            d, dp = v2(x + 1), v2(xp + 1)
            m, mp = (x + 1) >> d, (xp + 1) >> dp
            g = rp - (r + d)
            assert g >= 1
            assert g == v2(3**d * m - 1)
            lhs_u = mp * (1 << (dp + g))
            rhs_u = 3**d * m + (1 << g) - 1
            assert lhs_u == rhs_u
            hop_cases += 1

            if lhs_u != 3**d * m:
                theorem_u_drop_sign_mutation_fires += 1

            k = Fraction(data["G"][r], x + 1)
            kp = Fraction(data["G"][rp], xp + 1)
            predicted_ratio = Fraction(
                (1 << (d + g)) * 3**d * m,
                3**d * m + (1 << g) - 1,
            )
            assert kp / k == predicted_ratio
            assert Fraction(1 << (d + g - 1), 1) < predicted_ratio
            assert predicted_ratio < Fraction(1 << (d + g), 1)
            exact_headroom_checks += 1

        # Check the composed H* bounds for every pair at distance <= 8 hops.
        all_a = anchors(data)
        late_positions = [i for i, r in enumerate(all_a) if r >= seed.bit_length()]
        for pos in late_positions:
            for qhops in range(1, 9):
                if pos + qhops >= len(all_a):
                    break
                r, s = all_a[pos], all_a[pos + qhops]
                if s >= len(data["x"]) - 1:
                    break
                k_r = Fraction(data["G"][r], data["x"][r] + 1)
                k_s = Fraction(data["G"][s], data["x"][s] + 1)
                elapsed = s - r
                ratio = k_s / k_r
                assert (1 << (elapsed - qhops)) < ratio
                assert ratio < (1 << elapsed)
                composed_pair_cases += 1

    assert hop_cases > 0
    assert theorem_u_drop_sign_mutation_fires == hop_cases
    assert exact_headroom_checks == hop_cases
    return {
        "post_tape_anchor_count": post_tape_anchors,
        "consecutive_post_tape_hops": hop_cases,
        "composed_headroom_pair_checks": composed_pair_cases,
        "exact_headroom_checks": exact_headroom_checks,
        "near_critical_anchor_count": near_critical_anchors,
        "seeds_with_one_near_critical_anchor": seeds_with_one_near_critical,
        "seeds_with_two_near_critical_anchors": 0,
        "drop_2g_minus_1_sign_mutation_fires": theorem_u_drop_sign_mutation_fires,
    }


def check_synthetic_hops() -> dict[str, int]:
    hop_cases = 0
    near_start_cases = 0
    near_pair_cases = 0
    algebraic_headroom_cases = 0

    for d in range(1, 19):
        for m in range(1, 1002, 2):
            x = (1 << d) * m - 1
            exit_value = 3**d * m - 1
            g = v2(exit_value)
            xp = exit_value >> g
            dp = v2(xp + 1)
            mp = (xp + 1) >> dp
            assert mp * (1 << (dp + g)) == 3**d * m + (1 << g) - 1

            conductor = 1
            while conductor <= x + 1:
                conductor *= 3
            next_conductor = conductor * 3**d
            k = Fraction(conductor, x + 1)
            kp = Fraction(next_conductor, xp + 1)
            predicted = Fraction(
                (1 << (d + g)) * 3**d * m,
                3**d * m + (1 << g) - 1,
            )
            assert kp / k == predicted
            algebraic_headroom_cases += 1
            hop_cases += 1

            current_near = is_near_critical(conductor, d)
            next_near = is_near_critical(next_conductor, dp)
            near_start_cases += current_near
            near_pair_cases += current_near and next_near

    assert near_start_cases > 0
    assert near_pair_cases == 0
    return {
        "synthetic_autonomous_hops": hop_cases,
        "synthetic_headroom_checks": algebraic_headroom_cases,
        "synthetic_near_critical_starts": near_start_cases,
        "synthetic_near_critical_pairs": near_pair_cases,
    }


def exact_constant_certificate() -> dict[str, object]:
    assert 3**41 < 2**65
    assert 14 * 120 == 1680
    assert 1680 < 1681
    # The exact lower bracket 2^79 < 3^50, i.e. 79/50 < log2(3), supplies
    # the recorded (14/55)*log2(3) > (14/55)*(79/50) = 553/1375 bound.
    assert 2**79 < 3**50
    assert Fraction(14, 55) * Fraction(79, 50) == Fraction(553, 1375)
    # The L328-wall comparison uses only exact rational inequalities.
    assert Fraction(553, 1375) > Fraction(1, 360)
    return {
        "three_to_41": 3**41,
        "two_to_65": 2**65,
        "two_to_79": 2**79,
        "three_to_50": 3**50,
        "near_critical_epsilon": "14/41",
        "near_critical_power_form": "G^41 < 2^(55d)",
        "combined_exponent_numerator": 1680,
        "contradiction_exponent_numerator": 1681,
        "l328_lower_bracket": "2^79 < 3^50",
        "l328_surviving_face_gap_lower_bound": (
            "(14/55)*log2(3) > 553/1375"
        ),
        "l328_global_rhs_upper_bound": "1/(360*O^(143/10)) <= 1/360",
    }


# Exact-count pins for every displayed result (the staged exact-count gate
# of routes/deficit_correlation_closure's pd_horizon_check.py): any drift
# between a computed section and its pin fails the run before status PASS,
# so a false printed count or certificate value cannot stay green.
EXPECTED_RESULTS: dict[str, dict[str, object]] = {
    "general_transport": {
        "transport_cases": 283200,
        "canonical_endpoint_checks": 23600,
        "positive_q_cases": 30255,
        "omit_q_term_mutation_fires": 30255,
        "drop_omega_2N_injection_mutation_fires": 267321,
        "one_step_dropped_injection_mutation_fires": 12003,
    },
    "anchor_demand_transport": {
        "demand_to_demand_anchor_pairs": 70441,
        "zero_wrap_pairs": 70306,
        "positive_wrap_pairs": 135,
        "omit_positive_wrap_mutation_fires": 135,
        "drop_2g_minus_1_mutation_fires": 70441,
    },
    "real_orbits": {
        "post_tape_anchor_count": 561988,
        "consecutive_post_tape_hops": 555988,
        "composed_headroom_pair_checks": 4279904,
        "exact_headroom_checks": 555988,
        "near_critical_anchor_count": 73,
        "seeds_with_one_near_critical_anchor": 73,
        "seeds_with_two_near_critical_anchors": 0,
        "drop_2g_minus_1_sign_mutation_fires": 555988,
    },
    "synthetic_hops": {
        "synthetic_autonomous_hops": 9018,
        "synthetic_headroom_checks": 9018,
        "synthetic_near_critical_starts": 105,
        "synthetic_near_critical_pairs": 0,
    },
    "constant_certificate": {
        "three_to_41": 36472996377170786403,
        "two_to_65": 36893488147419103232,
        "two_to_79": 604462909807314587353088,
        "three_to_50": 717897987691852588770249,
        "near_critical_epsilon": "14/41",
        "near_critical_power_form": "G^41 < 2^(55d)",
        "combined_exponent_numerator": 1680,
        "contradiction_exponent_numerator": 1681,
        "l328_lower_bracket": "2^79 < 3^50",
        "l328_surviving_face_gap_lower_bound": "(14/55)*log2(3) > 553/1375",
        "l328_global_rhs_upper_bound": "1/(360*O^(143/10)) <= 1/360",
    },
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    result = {
        "stamp": "3.14",
        "arithmetic": "exact integers and fractions; no floating point",
        "python": platform.python_version(),
        "general_transport": check_general_transport(),
        "anchor_demand_transport": check_anchor_demand_transport(),
        "real_orbits": check_real_orbit_anchor_transport(),
        "synthetic_hops": check_synthetic_hops(),
        "constant_certificate": exact_constant_certificate(),
        "scope": (
            "Finite computation checks identities and mutation sensitivity, "
            "with every displayed result pinned to its exact value; the "
            "universal strip theorem is carried by the lead page's "
            "candidate-proof closing paragraph."
        ),
    }
    for section, expected in EXPECTED_RESULTS.items():
        assert result[section] == expected, (
            f"exact-count pin failed for {section}: "
            f"expected {expected}, got {result[section]}"
        )
    result["status"] = "PASS"
    source = Path(__file__).read_bytes()
    result["source_sha256"] = hashlib.sha256(source).hexdigest()
    destination = args.output_dir / "compatibility_transport_results.json"
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    print(f"WROTE {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
