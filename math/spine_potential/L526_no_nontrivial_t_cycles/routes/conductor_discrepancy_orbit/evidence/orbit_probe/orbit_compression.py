#!/usr/bin/env python3
"""Exact conductor-discrepancy compression of the j=7, r=5 census."""
from __future__ import annotations

import argparse
import csv
import json
import math
import time
from collections import Counter, defaultdict
from pathlib import Path

CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1]


def convergents() -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for a in CF:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        out.append((p, q))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return out


def standard_word(j: int) -> tuple[int, ...]:
    old, cur = (1,), (2,)
    if j == 0:
        return old
    if j == 1:
        return cur
    for k in range(2, j + 1):
        old, cur = cur, cur * CF[k] + old
    return cur


def rho_mod(word: tuple[int, ...], modulus: int) -> int:
    height = 0
    value = 0
    for letter in word:
        value = (3 * value + pow(2, height, modulus)) % modulus
        height += letter
    return value


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--states-tsv", required=True, type=Path)
    parser.add_argument("--triples-tsv", required=True, type=Path)
    parser.add_argument("--census-json", required=True, type=Path)
    parser.add_argument("--timeout-seconds", type=int, default=1800)
    args = parser.parse_args()
    start = time.monotonic()
    deadline = start + args.timeout_seconds

    conv = convergents()
    j, r = 7, 5
    p, q = conv[j]
    _, qnext = conv[j + 1]
    pr, qr = conv[r]
    word = standard_word(j)
    assert len(word) == q and sum(word) == p
    modulus = abs((1 << pr) - 3**qr)
    dj = (1 << p) - 3**q
    assert dj > 0 and math.gcd(dj, modulus) == 1
    inverse = pow(dj, -1, modulus)
    inv2 = pow(2, -1, modulus)
    window = q * qnext
    bezout_a = pow(qr, -1, pr)
    bezout_b = (qr * bezout_a - 1) // pr
    assert qr * bezout_a - pr * bezout_b == 1
    orbit_generator = (
        pow(2, bezout_a, modulus) * pow(3, -bezout_b, modulus)
    ) % modulus
    orbit_scale = pow(3, q - 1, modulus)
    endpoint_delta = qr * p - pr * q

    heights = [0]
    for letter in word:
        heights.append(heights[-1] + letter)

    z_sites: dict[int, list[int]] = defaultdict(list)
    z_terms: dict[int, int] = {}
    factorization_checks = 0
    for s in range(1, q):
        z = qr * heights[s] - pr * s
        direct = (
            pow(3, q - 1 - s, modulus)
            * pow(2, heights[s], modulus)
        ) % modulus
        orbit_value = (
            orbit_scale * pow(orbit_generator, z, modulus)
        ) % modulus
        assert orbit_value == direct
        if z in z_terms:
            assert z_terms[z] == direct
        else:
            z_terms[z] = direct
        z_sites[z].append(s)
        factorization_checks += 1

    options: list[list[tuple[int, int, int]]] = [[] for _ in range(q)]
    plus_sites: dict[int, list[int]] = defaultdict(list)
    minus_sites: dict[int, list[int]] = defaultdict(list)
    state_deltas: dict[tuple[int, int], int] = {}
    for s in range(1, q):
        z = qr * heights[s] - pr * s
        term = z_terms[z]
        direct = (
            pow(3, q - 1 - s, modulus)
            * pow(2, heights[s], modulus)
        ) % modulus
        assert term == direct
        if word[s - 1] >= 2:
            options[s].append((-1, (-term * inv2) % modulus, z))
            minus_sites[z].append(s)
            state_deltas[(z, -1)] = (-term * inv2) % modulus
        if word[s] >= 2:
            options[s].append((1, term, z))
            plus_sites[z].append(s)
            state_deltas[(z, 1)] = term

    base = rho_mod(word, modulus)
    orbit_sum = sum(
        pow(orbit_generator, qr * heights[s] - pr * s, modulus)
        for s in range(q)
    ) % modulus
    assert base == orbit_scale * orbit_sum % modulus
    denominator = (pow(orbit_generator, endpoint_delta, modulus) - 1) % modulus
    assert dj % modulus == pow(3, q, modulus) * denominator % modulus
    normalized_factor = pow(3, -1, modulus) * pow(
        denominator, -1, modulus
    ) % modulus
    raw = valid = in_window = zero_pin_count = 0
    min_positive_pin: int | None = None
    min_positive_pin_configuration: list[int] | None = None
    nearest_above_window_pin: int | None = None
    nearest_above_window_configuration: list[int] | None = None
    state_triple_counts: Counter[
        tuple[tuple[int, int], tuple[int, int], tuple[int, int]]
    ] = Counter()
    state_triple_pins: dict[
        tuple[tuple[int, int], tuple[int, int], tuple[int, int]], int
    ] = {}
    for s1 in range(1, q - 4):
        for s2 in range(s1 + 2, q - 2):
            for s3 in range(s2 + 2, q):
                raw += 8
                for c1, d1, z1 in options[s1]:
                    for c2, d2, z2 in options[s2]:
                        for c3, d3, z3 in options[s3]:
                            valid += 1
                            x = ((base + d1 + d2 + d3) % modulus) * inverse
                            x %= modulus
                            config = [s1, s2, s3, c1, c2, c3]
                            key = tuple(
                                sorted(((z1, c1), (z2, c2), (z3, c3)))
                            )
                            state_triple_counts[key] += 1
                            if key in state_triple_pins:
                                assert state_triple_pins[key] == x
                            else:
                                state_triple_pins[key] = x
                            if x == 0:
                                zero_pin_count += 1
                            elif min_positive_pin is None or x < min_positive_pin:
                                min_positive_pin = x
                                min_positive_pin_configuration = config
                            if x > window and (
                                nearest_above_window_pin is None
                                or x < nearest_above_window_pin
                            ):
                                nearest_above_window_pin = x
                                nearest_above_window_configuration = config
                            in_window += int(1 <= x <= window)
                if time.monotonic() > deadline:
                    raise TimeoutError("registered timeout reached")

    assert min_positive_pin is not None
    assert min_positive_pin_configuration is not None
    assert nearest_above_window_pin is not None
    assert nearest_above_window_configuration is not None

    primary = {
        int(cell["j"]): cell
        for cell in json.loads(args.census_json.read_text())["cells"]
    }[j]
    comparison = {
        "raw_signed_configurations": raw,
        "letter_valid_configurations": valid,
        "in_window_survivors": in_window,
        "window_misses": valid - in_window,
        "zero_pin_count": zero_pin_count,
        "min_positive_pin": min_positive_pin,
        "min_positive_pin_configuration": min_positive_pin_configuration,
        "nearest_above_window_pin": nearest_above_window_pin,
        "nearest_above_window_margin": nearest_above_window_pin - window,
        "nearest_above_window_configuration": (
            nearest_above_window_configuration
        ),
    }
    for key, value in comparison.items():
        assert primary[key] == value, f"primary mismatch: {key}"

    # A separate left-to-right dynamic program counts the same legal
    # signed-state multisets without enumerating site triples.  The boolean
    # records whether the immediately preceding site was selected.
    dp: dict[
        tuple[bool, tuple[tuple[int, int], ...]], int
    ] = {(False, ()): 1}
    for s in range(1, q):
        next_dp: dict[
            tuple[bool, tuple[tuple[int, int], ...]], int
        ] = defaultdict(int)
        for (previous_selected, key), count in dp.items():
            next_dp[(False, key)] += count
            if not previous_selected and len(key) < 3:
                for c, _, z in options[s]:
                    next_key = tuple(sorted(key + ((z, c),)))
                    next_dp[(True, next_key)] += count
        dp = dict(next_dp)
        if time.monotonic() > deadline:
            raise TimeoutError("registered timeout reached in state DP")
    dp_triple_counts: Counter[
        tuple[tuple[int, int], tuple[int, int], tuple[int, int]]
    ] = Counter()
    for (_, key), count in dp.items():
        if len(key) == 3:
            dp_triple_counts[key] += count
    assert dp_triple_counts == state_triple_counts
    assert sum(dp_triple_counts.values()) == valid

    triple_rows = []
    normalized_pin_checks = 0
    for key in sorted(state_triple_counts):
        ((z1, c1), (z2, c2), (z3, c3)) = key
        x = (
            (
                base
                + state_deltas[(z1, c1)]
                + state_deltas[(z2, c2)]
                + state_deltas[(z3, c3)]
            )
            % modulus
        ) * inverse % modulus
        assert state_triple_pins[key] == x
        normalized_perturbation = 0
        for z, c in key:
            coefficient = 1 if c == 1 else -inv2
            normalized_perturbation += (
                coefficient * pow(orbit_generator, z, modulus)
            )
        normalized_x = (
            (orbit_sum + normalized_perturbation) % modulus
        ) * normalized_factor % modulus
        assert normalized_x == x
        normalized_pin_checks += 1
        triple_rows.append(
            {
                "z1": z1,
                "c1": c1,
                "z2": z2,
                "c2": c2,
                "z3": z3,
                "c3": c3,
                "pin_x": x,
                "site_configuration_multiplicity": state_triple_counts[key],
                "in_window": int(1 <= x <= window),
            }
        )
    with args.triples_tsv.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=list(triple_rows[0]), delimiter="\t"
        )
        writer.writeheader()
        writer.writerows(triple_rows)

    state_rows = []
    for z in sorted(z_sites):
        state_rows.append(
            {
                "z": z,
                "term_mod_Dr": z_terms[z],
                "all_sites": ",".join(map(str, z_sites[z])),
                "minus_sites": ",".join(map(str, minus_sites[z])),
                "plus_sites": ",".join(map(str, plus_sites[z])),
                "site_multiplicity": len(z_sites[z]),
                "minus_multiplicity": len(minus_sites[z]),
                "plus_multiplicity": len(plus_sites[z]),
            }
        )
    with args.states_tsv.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=list(state_rows[0]), delimiter="\t"
        )
        writer.writeheader()
        writer.writerows(state_rows)

    result = {
        "status": "pass",
        "arithmetic": "Python exact integers",
        "cell": {"j": j, "r": r, "p_j": p, "q_j": q},
        "identity": {
            "state": "z_s = q_r E_s - p_r s",
            "reason": (
                "equal z implies boundary-coordinate difference is an "
                "integer multiple of (p_r,q_r), and "
                "2^p_r == 3^q_r (mod |D_r|)"
            ),
            "bezout": {
                "a": bezout_a,
                "b": bezout_b,
                "identity": "q_r*a - p_r*b = 1",
            },
            "geometric_orbit": {
                "generator_G_mod_Dr": orbit_generator,
                "scale_C_mod_Dr": orbit_scale,
                "formula": (
                    "3^(q_j-1-s) 2^E_s == C G^z_s "
                    "(mod |D_r|)"
                ),
            },
            "normalized_pin": {
                "endpoint_delta": endpoint_delta,
                "formula": (
                    "x == 3^-1 (sum_s G^z_s + sum_i "
                    "lambda_c_i G^z_i) / (G^endpoint_delta - 1) "
                    "(mod |D_r|)"
                ),
                "base_orbit_sum_mod_Dr": orbit_sum,
                "state_triple_checks": normalized_pin_checks,
                "mismatches": 0,
            },
            "factorization_checks": factorization_checks,
            "factorization_mismatches": 0,
        },
        "state_space": {
            "interior_boundaries": q - 1,
            "z_state_count": len(z_sites),
            "z_min": min(z_sites),
            "z_max": max(z_sites),
            "term_residue_count": len(set(z_terms.values())),
            "allowed_signed_state_count": len(
                {
                    (z, sign)
                    for z in z_sites
                    for sign, sites in (
                        (-1, minus_sites[z]),
                        (1, plus_sites[z]),
                    )
                    if sites
                }
            ),
            "max_site_multiplicity": max(map(len, z_sites.values())),
            "realized_signed_state_triples": len(state_triple_counts),
            "distinct_pins_from_state_triples": len(
                set(state_triple_pins.values())
            ),
            "site_configurations_per_state_triple": (
                f"{valid}/{len(state_triple_counts)}"
            ),
        },
        "state_dp": {
            "method": (
                "left-to-right nonadjacency automaton keyed by sorted "
                "signed-z multiset"
            ),
            "realized_triples": len(dp_triple_counts),
            "weighted_configurations": sum(dp_triple_counts.values()),
            "matches_direct_factored_enumeration": True,
        },
        "factored_census": comparison,
        "seconds": time.monotonic() - start,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
