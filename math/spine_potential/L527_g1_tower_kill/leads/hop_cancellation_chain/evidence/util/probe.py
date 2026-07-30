#!/usr/bin/env python3
"""Exact bounded probe of the ramp truncations and the F4 block match.

All arithmetic is Python integer arithmetic.  A truncation at scale M is the
least nonnegative residue

    R_M = -C_M 3^{-O_M} (mod 2^M).

The mismatch search is explicitly censored after ``extension`` letters beyond
M.  No probability or independence model is used.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path


def shortcut(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def carry_stream(word: list[int]) -> tuple[list[int], list[int]]:
    carry = 0
    ones = 0
    carries = [0]
    counts = [0]
    for k, letter in enumerate(word):
        if letter:
            carry = 3 * carry + (1 << k)
            ones += 1
        carries.append(carry)
        counts.append(ones)
    return carries, counts


def residue(carry: int, ones: int, scale: int) -> int:
    modulus = 1 << scale
    return (-carry * pow(pow(3, -1, modulus), ones, modulus)) % modulus


def ramp_word(min_blocks: int, min_length: int) -> tuple[list[int], list[dict]]:
    word: list[int] = []
    anchors: list[dict] = []
    j = 0
    while j < min_blocks or len(word) < min_length:
        depth = j + 2
        r = len(word)
        word.extend([1] * depth)
        e = len(word)
        word.append(0)
        anchors.append({"j": j, "r": r, "d": depth, "e": e, "g": 1})
        j += 1
    return word, anchors


def orbit_until_mismatch(
    seed: int, template: list[int], limit: int
) -> tuple[list[int], int | None]:
    word: list[int] = []
    x = seed
    mismatch = None
    for k in range(limit):
        letter = x & 1
        word.append(letter)
        if letter != template[k]:
            mismatch = k
            break
        x = shortcut(x)
    return word, mismatch


def f4_check(
    seed: int,
    carries: list[int],
    counts: list[int],
    r: int,
    e: int,
    g: int,
    rp: int,
    next_depth: int,
) -> dict:
    """Check the F4 window and its pending-one defect.

    ``xi >> e`` means the binary tail of the compatible representative of
    xi, exactly as in the survey's P8b calibration.  At a post-tape hop the
    lower e bits of xi are the integer seed.
    """

    length = g + next_depth
    window_modulus = 1 << (length + 1)
    xi_modulus = 1 << (e + length + 1)
    inv3_xi = pow(3, -1, xi_modulus)
    xi = (
        -(carries[r] + (1 << r))
        * pow(inv3_xi, counts[r], xi_modulus)
    ) % xi_modulus
    lower_seed = xi % (1 << e) == seed
    rhs = (xi >> e) % window_modulus
    inv3_window = pow(3, -1, window_modulus)
    rotation = pow(inv3_window, counts[rp], window_modulus)
    lhs = (((1 << g) - 1) * rotation) % window_modulus
    diff = (rhs - lhs) % window_modulus
    congruence = diff % (1 << length) == 0
    defect = congruence and ((diff >> length) & 1) == 1
    return {
        "r": r,
        "e": e,
        "g": g,
        "rp": rp,
        "next_depth": next_depth,
        "length": length,
        "lower_bits_are_seed": lower_seed,
        "lhs_mod_2_Lplus1": lhs,
        "rhs_mod_2_Lplus1": rhs,
        "congruence_mod_2_L": congruence,
        "pending_one_at_L": defect,
        "_rotation": rotation,
    }


def dynamic_anchors(word: list[int]) -> list[dict]:
    anchors: list[dict] = []
    k = 0
    while k < len(word):
        while k < len(word) and word[k] == 0:
            k += 1
        if k >= len(word):
            break
        r = k
        while k < len(word) and word[k] == 1:
            k += 1
        e = k
        while k < len(word) and word[k] == 0:
            k += 1
        if k >= len(word):
            break
        anchors.append({"r": r, "d": e - r, "e": e, "g": k - e, "rp": k})
    return anchors


def mutation_calibration() -> dict:
    """Find one non-vacuous integer F4 hop and mutate each side."""

    for seed in (27, 703, 12345, (1 << 16) + 1):
        word: list[int] = []
        x = seed
        for _ in range(600):
            word.append(x & 1)
            x = shortcut(x)
        carries, counts = carry_stream(word)
        anchors = dynamic_anchors(word)
        by_r = {a["r"]: a for a in anchors}
        for hop in anchors:
            nxt = by_r.get(hop["rp"])
            if nxt is None or hop["r"] < seed.bit_length() + 2:
                continue
            check = f4_check(
                seed,
                carries,
                counts,
                hop["r"],
                hop["e"],
                hop["g"],
                hop["rp"],
                nxt["d"],
            )
            if not (
                check["lower_bits_are_seed"]
                and check["congruence_mod_2_L"]
                and check["pending_one_at_L"]
            ):
                continue
            length = check["length"]
            modulus_L = 1 << length
            modulus_L1 = 1 << (length + 1)
            rotation = check.pop("_rotation")
            lhs_plus = (((1 << hop["g"]) + 1) * rotation) % modulus_L1
            rhs_flip = check["rhs_mod_2_Lplus1"] ^ 1
            plus_breaks = (
                lhs_plus - check["rhs_mod_2_Lplus1"]
            ) % modulus_L != 0
            flip_breaks = (
                check["lhs_mod_2_Lplus1"] - rhs_flip
            ) % modulus_L != 0
            return {
                "seed": seed,
                "baseline": check,
                "mutation_M": {
                    "description": "replace 2^g-1 by 2^g+1",
                    "mutated_lhs_mod_2_Lplus1": lhs_plus,
                    "breaks_mod_2_L": plus_breaks,
                },
                "mutation_B": {
                    "description": "flip bit 0 of the matched xi tape window",
                    "mutated_rhs_mod_2_Lplus1": rhs_flip,
                    "breaks_mod_2_L": flip_breaks,
                },
            }
    raise RuntimeError("no non-vacuous post-tape calibration hop found")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--blocks", type=int, default=90)
    parser.add_argument("--start-block", type=int, default=12)
    parser.add_argument("--extension", type=int, default=512)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    started = time.monotonic()
    # r_blocks is the boundary after the first ``blocks`` complete blocks.
    base_word, base_anchors = ramp_word(args.blocks + 1, 0)
    last_boundary = base_anchors[args.blocks]["r"]
    word, anchors = ramp_word(
        args.blocks + 12, last_boundary + args.extension + 256
    )
    carries_template, counts_template = carry_stream(word)

    rows = []
    all_prefixes = True
    all_hops = True
    total_sustainable_hops = 0
    total_guaranteed_hops = 0
    censored = 0
    max_chain = None

    for boundary in range(args.start_block, args.blocks + 1):
        scale = anchors[boundary]["r"]
        seed = residue(carries_template[scale], counts_template[scale], scale)
        bitlength = seed.bit_length()
        limit = scale + args.extension
        actual_word, mismatch = orbit_until_mismatch(seed, word, limit)
        prefix_verified = mismatch is None or mismatch >= scale
        all_prefixes = all_prefixes and prefix_verified
        if mismatch is None:
            censored += 1
            match_end = limit
        else:
            match_end = mismatch

        carries_actual, counts_actual = carry_stream(actual_word)
        first_hop = next(
            (
                j
                for j in range(len(anchors) - 1)
                if anchors[j]["r"] >= bitlength
            ),
            None,
        )
        checks = []
        paid = 0
        guaranteed_paid = 0
        sustainable_hops = 0
        guaranteed_hops = 0
        if first_hop is not None:
            j = first_hop
            while (
                j + 1 < len(anchors)
                and anchors[j + 1]["e"] <= match_end
                and anchors[j + 1]["e"] <= len(actual_word)
            ):
                a = anchors[j]
                nxt = anchors[j + 1]
                check = f4_check(
                    seed,
                    carries_actual,
                    counts_actual,
                    a["r"],
                    a["e"],
                    a["g"],
                    nxt["r"],
                    nxt["d"],
                )
                check.pop("_rotation")
                checks.append(check)
                hop_ok = (
                    check["lower_bits_are_seed"]
                    and check["congruence_mod_2_L"]
                    and check["pending_one_at_L"]
                )
                all_hops = all_hops and hop_ok
                sustainable_hops += 1
                paid += check["length"]
                if nxt["e"] <= scale:
                    guaranteed_hops += 1
                    guaranteed_paid += check["length"]
                j += 1

        total_sustainable_hops += sustainable_hops
        total_guaranteed_hops += guaranteed_hops
        row = {
            "boundary_after_blocks": boundary,
            "M": scale,
            "R_M": str(seed),
            "bitlength": bitlength,
            "available_tape_slack_M_minus_bitlength": scale - bitlength,
            "first_mismatch": mismatch,
            "search_censored_at": limit if mismatch is None else None,
            "prefix_M_verified": prefix_verified,
            "first_post_bitlength_hop_index": first_hop,
            "guaranteed_complete_hops": guaranteed_hops,
            "guaranteed_paid_length": guaranteed_paid,
            "sustainable_complete_hops_before_mismatch": sustainable_hops,
            "sustainable_paid_length": paid,
            "f4_checks": checks,
        }
        rows.append(row)
        key = (sustainable_hops, paid, scale - bitlength)
        if max_chain is None or key > max_chain[0]:
            max_chain = (key, row)

    mutation = mutation_calibration()
    mutation_ok = (
        mutation["mutation_M"]["breaks_mod_2_L"]
        and mutation["mutation_B"]["breaks_mod_2_L"]
    )
    calibration = mutation["baseline"]
    calibration_ok = (
        calibration["lower_bits_are_seed"]
        and calibration["congruence_mod_2_L"]
        and calibration["pending_one_at_L"]
    )
    integrity = {
        "all_truncation_prefixes_verified": all_prefixes,
        "all_contained_F4_checks_passed": all_hops,
        "mutation_baseline_nonvacuous_and_passed": calibration_ok,
        "both_mutations_detected": mutation_ok,
        "row_count_correct": len(rows) == args.blocks - args.start_block + 1,
    }
    result = {
        "probe": "hop_cancellation_chain_template_defect",
        "arithmetic": "exact Python integers",
        "bounds": {
            "ramp_blocks": args.blocks,
            "boundary_blocks_inclusive": [args.start_block, args.blocks],
            "mismatch_extension_letters": args.extension,
        },
        "truncation_count": len(rows),
        "mismatch_searches_censored": censored,
        "total_guaranteed_complete_hops": total_guaranteed_hops,
        "total_sustainable_complete_hops_before_mismatch": total_sustainable_hops,
        "maximum_chain_row": max_chain[1] if max_chain else None,
        "truncations": rows,
        "mutation_calibration": mutation,
        "integrity_assertions": integrity,
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if all(integrity.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
