#!/usr/bin/env python3
"""Exact full-battery probe for LEADS 20.4-3 and 20.4-4 (R1--R5).

This is an independent adaptation of the survey recipe.  It adds an explicit
THEOREM-U/conductor-ratio check (R5), an exhaustive cylinder-bijection check
through a command-line word length, timeout accounting, and machine-readable
output.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from fractions import Fraction
from pathlib import Path


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def orbit_to_one(seed: int, cap: int, tail: int) -> list[int] | None:
    xs = [seed]
    x = seed
    while x != 1 and len(xs) < cap:
        x = T(x)
        xs.append(x)
    if x != 1:
        return None
    for _ in range(tail):
        x = T(x)
        xs.append(x)
    return xs


def analyze(xs: list[int]) -> tuple[list[int], list[bool], list[dict]]:
    n = len(xs)
    a = [v2(x + 1) for x in xs]
    b = [3 * a[k] - 2 * k for k in range(n)]
    suffix = [0] * n
    m = -10**100
    for k in range(n - 1, -1, -1):
        m = max(m, b[k])
        suffix[k] = m
    pd = [b[k] == suffix[k] for k in range(n)]
    anchors = []
    for k in range(n):
        if a[k] >= 1 and (k == 0 or a[k - 1] == 0):
            d = a[k]
            e = k + d
            if e >= n:
                break
            anchors.append(
                {
                    "r": k,
                    "d": d,
                    "m": (xs[k] + 1) >> d,
                    "e": e,
                    "Q": suffix[e] + 2 * e,
                    "pd": pd[k],
                    "S": 3 * d - 2 * k,
                }
            )
    return a, pd, anchors


def cylinder_residue(word: list[int]) -> int:
    c = o = 0
    for n, bit in enumerate(word):
        if bit:
            c = 3 * c + (1 << n)
            o += 1
    modulus = 1 << len(word)
    return (-c * pow(3**o, -1, modulus)) % modulus


def check_cylinder(max_length: int) -> dict:
    words = residues = 0
    for length in range(1, max_length + 1):
        seen: set[int] = set()
        for mask in range(1 << length):
            word = [(mask >> k) & 1 for k in range(length)]
            r = cylinder_residue(word)
            if r in seen:
                raise AssertionError(("cylinder collision", length, mask, r))
            seen.add(r)
            seed = r if r else (1 << length)
            x = seed
            actual = []
            for _ in range(length):
                actual.append(x & 1)
                x = T(x)
            if actual != word:
                raise AssertionError(("cylinder parity", length, mask, r))
            words += 1
        if seen != set(range(1 << length)):
            raise AssertionError(("cylinder not onto", length))
        residues += len(seen)
    return {
        "max_length": max_length,
        "words_checked": words,
        "residues_checked": residues,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-start", type=int, required=True)
    ap.add_argument("--seed-stop", type=int, required=True)
    ap.add_argument("--skeleton-n-min", type=int, required=True)
    ap.add_argument("--skeleton-n-max", type=int, required=True)
    ap.add_argument("--orbit-cap", type=int, required=True)
    ap.add_argument("--tail", type=int, default=48)
    ap.add_argument("--word-max-length", type=int, required=True)
    ap.add_argument("--timeout-seconds", type=float, required=True)
    ap.add_argument("--json-out", type=Path, required=True)
    args = ap.parse_args()
    assert 1 <= args.seed_start < args.seed_stop
    assert args.skeleton_n_min <= args.skeleton_n_max
    deadline = time.monotonic() + args.timeout_seconds

    seeds = list(range(args.seed_start, args.seed_stop))
    seeds += [
        (1 << n) - c
        for n in range(args.skeleton_n_min, args.skeleton_n_max + 1)
        for c in (1, 3, 5)
    ]
    counts = {
        "seeds_requested": len(seeds),
        "seeds_distinct": 0,
        "seeds_converged_within_cap": 0,
        "seeds_not_converged_within_cap": 0,
        "R1_form2": 0,
        "R1_carry_mutation_fired": 0,
        "R1_floor_mutation_fired": 0,
        "R2_jdrop": 0,
        "R2_discounted_telescope": 0,
        "R2_drop_tau_mutation_fired": 0,
        "R3_clock": 0,
        "R4_transport": 0,
        "R4_least_face": 0,
        "R5_theorem_u": 0,
        "R5_conductor_ratio_in_half_one": 0,
        "R5_g1_factor2_bank_face": 0,
    }
    failures: list[list] = []
    seen_seeds: set[int] = set()
    unique_hop_fingerprints: set[tuple] = set()
    timed_out = False

    for index, seed in enumerate(seeds):
        if index % 32 == 0 and time.monotonic() >= deadline:
            timed_out = True
            break
        if seed < 1 or seed in seen_seeds:
            continue
        seen_seeds.add(seed)
        counts["seeds_distinct"] += 1
        xs = orbit_to_one(seed, args.orbit_cap, args.tail)
        if xs is None:
            counts["seeds_not_converged_within_cap"] += 1
            continue
        counts["seeds_converged_within_cap"] += 1
        a, pd, anchors = analyze(xs)
        horizon = len(xs) - (args.tail - 8)
        pd_anchors = [a0 for a0 in anchors if a0["pd"] and a0["e"] < horizon]
        chains: list[list[tuple[dict, dict]]] = []
        current: list[tuple[dict, dict]] = []
        for i in range(len(pd_anchors) - 1):
            left, right = pd_anchors[i], pd_anchors[i + 1]
            ok = left["Q"] > 0 and right["Q"] > 0
            if ok:
                for k in range(left["r"] + 1, right["r"]):
                    if pd[k] and a[k] == 0:
                        ok = False
                        break
            if ok:
                current.append((left, right))
            else:
                if current:
                    chains.append(current)
                current = []
        if current:
            chains.append(current)

        for chain in chains:
            for left, right in chain:
                d, r, e, q, m = (
                    left["d"],
                    left["r"],
                    left["e"],
                    left["Q"],
                    left["m"],
                )
                dn, rn = right["d"], right["r"]
                tau = rn - e
                if q != 3 * dn - 2 * tau:
                    failures.append(["attainment", seed, r, q, dn, tau])
                    continue
                h = -(-q // 5)
                j, slack = d - h, 5 * h - q
                if left["S"] - right["S"] != 5 * j + slack:
                    failures.append(["R2_jdrop", seed, r])
                else:
                    counts["R2_jdrop"] += 1

                run = 0
                for t in range(r, e):
                    if pd[t]:
                        run += 1
                    else:
                        break
                if run - 1 != j:
                    failures.append(["R3_clock", seed, r, run - 1, j])
                else:
                    counts["R3_clock"] += 1

                previous = None
                for anchor in anchors:
                    if anchor["r"] < rn:
                        previous = anchor
                    else:
                        break
                if previous is None or previous["e"] > rn:
                    continue
                dp, mp = previous["d"], previous["m"]
                g = rn - previous["e"]
                if g < 1:
                    continue
                qn = right["Q"]
                hn = -(-qn // 5)
                jn = dn - hn
                exponent = g + hn + jn
                modulus2 = 1 << (exponent + 1)
                lhs = pow(3, dp, modulus2) * (mp % modulus2) % modulus2
                rhs = (1 - (1 << g) + (1 << exponent)) % modulus2
                if lhs != rhs:
                    failures.append(["R1_form2", seed, rn])
                else:
                    counts["R1_form2"] += 1
                rhs_mut = ((1 << g) - 1 + (1 << exponent)) % modulus2
                counts["R1_carry_mutation_fired"] += lhs != rhs_mut
                counts["R1_floor_mutation_fired"] += qn % 5 != 0 and qn // 5 != hn

                modulus3 = 3**dp
                rho = (
                    ((1 << g) - 1)
                    * pow(1 << (dn + g), -1, modulus3)
                ) % modulus3
                mprime = right["m"]
                if mprime % modulus3 != rho:
                    failures.append(["R4_transport", seed, rn])
                else:
                    counts["R4_transport"] += 1
                    if mprime < modulus3:
                        if mprime != rho:
                            failures.append(["R4_least", seed, rn])
                        else:
                            counts["R4_least_face"] += 1

                carry = (1 << g) - 1
                theorem_u_lhs = mprime * (1 << (dn + g))
                theorem_u_rhs = (3**dp) * mp + carry
                if theorem_u_lhs != theorem_u_rhs:
                    failures.append(["R5_theorem_u", seed, rn])
                else:
                    counts["R5_theorem_u"] += 1
                base = (3**dp) * mp
                # Exact logarithm-free form of -1 < room-comparison < 0:
                # 1/2 < base/(base+carry) < 1.
                if not (base < base + carry < 2 * base):
                    failures.append(["R5_ratio", seed, rn, base, carry])
                else:
                    counts["R5_conductor_ratio_in_half_one"] += 1
                if g == 1 and mprime < 2 * mp and mp < 2 * mprime:
                    counts["R5_g1_factor2_bank_face"] += 1
                unique_hop_fingerprints.add((dp, mp, g, dn, mprime, qn, jn))

            if len(chain) >= 2:
                d0 = chain[0][0]["d"]
                dlast = chain[-1][1]["d"]
                acc = Fraction(0)
                acc_mut = Fraction(0)
                weight = Fraction(1)
                for left, right in chain:
                    q, d = left["Q"], left["d"]
                    tau = right["r"] - left["e"]
                    h = -(-q // 5)
                    j, slack = d - h, 5 * h - q
                    acc += weight * (5 * j + slack - 2 * tau)
                    acc_mut += weight * (5 * j + slack)
                    weight *= Fraction(3, 5)
                if 5 * d0 != acc + weight * 5 * dlast:
                    failures.append(["R2_telescope", seed])
                else:
                    counts["R2_discounted_telescope"] += 1
                counts["R2_drop_tau_mutation_fired"] += (
                    5 * d0 != acc_mut + weight * 5 * dlast
                )

    cylinder = None
    if not timed_out and time.monotonic() < deadline:
        cylinder = check_cylinder(args.word_max_length)
    elif not timed_out:
        timed_out = True

    result = {
        "parameters": vars(args) | {"json_out": str(args.json_out)},
        "arithmetic": "exact integers and Fraction",
        "timed_out": timed_out,
        "counts": counts,
        "unique_hop_fingerprints": len(unique_hop_fingerprints),
        "cylinder": cylinder,
        "failures": failures[:100],
        "failure_count": len(failures),
    }
    args.json_out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    if failures:
        sys.exit(1)
    if timed_out:
        sys.exit(2)
    if not counts["R1_carry_mutation_fired"]:
        raise AssertionError("carry mutation did not fire")
    if not counts["R2_drop_tau_mutation_fired"]:
        raise AssertionError("discounted-telescope mutation did not fire")
    print("FULL BATTERY PASS")


if __name__ == "__main__":
    main()
