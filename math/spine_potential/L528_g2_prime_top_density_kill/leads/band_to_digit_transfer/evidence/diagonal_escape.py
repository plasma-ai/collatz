#!/usr/bin/env python3
"""Exact driver for the diagonal cylinder-escape class.

For several nonperiodic finite control prefixes, construct the P/Q macro-word
recursively.  At each exclusion block the current least cylinder seed is
forced out, and the next least representative must strictly increase.

The firing mutation replaces the required negative affine carry by the
positive one and checks that the resulting integer fails the parity prefix.
Standard library only; the result destination is configurable.
"""

from __future__ import annotations

import argparse
import json
from itertools import product
from pathlib import Path


def block(m: int) -> str:
    return "10" + "110" * m


P = block(3) + block(4)
Q = block(4) + block(3)


def affine(word: str):
    """Return (3^O,c) for T_word(x)=(3^O*x+c)/2^len(word)."""
    multiplier = 1
    carry = 0
    for j, bit in enumerate(word):
        if bit == "1":
            multiplier *= 3
            carry = 3 * carry + (1 << j)
    return multiplier, carry


def least_seed(word: str):
    if not word:
        return 1, 1
    multiplier, carry = affine(word)
    modulus = 1 << len(word)
    residue = (-carry) * pow(multiplier, -1, modulus) % modulus
    seed = residue if residue else modulus
    numerator = multiplier * seed + carry
    assert numerator % modulus == 0
    endpoint = numerator // modulus
    return seed, endpoint


def shortcut_run(x: int, count: int):
    bits = []
    for _ in range(count):
        bits.append("1" if x & 1 else "0")
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    return "".join(bits), x


def shortcut_bits(x: int, count: int) -> str:
    return shortcut_run(x, count)[0]


def parse_depths(word: str):
    depths = []
    gaps = []
    i = 0
    while i < len(word):
        assert word[i] == "1"
        j = i
        while j < len(word) and word[j] == "1":
            j += 1
        depths.append(j - i)
        if j == len(word):
            break
        z = j
        while z < len(word) and word[z] == "0":
            z += 1
        gaps.append(z - j)
        i = z
    return depths, gaps


def mantissa_cylinder(depths: list[int], gaps: list[int], hops: int):
    """Return (H,r) for the filed odd mantissa cylinder at `hops`."""
    h = dsum = carry = 0
    for j in range(hops):
        carry = 3 ** depths[j] * carry + (1 << h) * (
            (1 << gaps[j]) - 1
        )
        dsum += depths[j]
        h += gaps[j] + depths[j + 1]
    modulus = 1 << (h + 1)
    residue = ((1 << h) - carry) * pow(3, -dsum, modulus) % modulus
    assert residue & 1
    return h, residue


def construct(control_name: str, control, stages: int):
    word = ""
    rows = []
    wrong_sign_fires = 0
    for n in range(stages):
        old_length = len(word)
        old_seed, endpoint = least_seed(word)
        realized_prefix, direct_endpoint = shortcut_run(old_seed, len(word))
        assert realized_prefix == word
        assert direct_endpoint == endpoint
        actual_next = shortcut_bits(endpoint, len(P))
        exclusion = Q if actual_next == P else P
        assert exclusion != actual_next

        excluded_word = word + exclusion
        excluded_seed, _ = least_seed(excluded_word)
        assert shortcut_bits(excluded_seed, len(excluded_word)) == excluded_word
        assert excluded_seed >= old_seed + (1 << old_length)
        assert excluded_seed % (1 << len(word)) == old_seed % (
            1 << len(word)
        ) if word else True

        free_block = Q if control(n) else P
        word = excluded_word + free_block
        new_seed, _ = least_seed(word)
        assert shortcut_bits(new_seed, len(word)) == word
        assert new_seed >= excluded_seed > old_seed
        mantissa_seed = (new_seed + 1) // 2
        assert new_seed % 4 == 1
        assert mantissa_seed & 1
        aligned_depths, aligned_gaps = parse_depths(word)
        hops = len(aligned_depths) - 1
        h, direct_mantissa = mantissa_cylinder(
            aligned_depths, aligned_gaps, hops
        )
        assert h == len(word) - 2
        assert direct_mantissa == mantissa_seed
        if n > 0:
            old_mantissa = (old_seed + 1) // 2
            assert mantissa_seed >= old_mantissa + (1 << (old_length - 1))

        multiplier, carry = affine(word)
        modulus = 1 << len(word)
        wrong = carry * pow(multiplier, -1, modulus) % modulus
        wrong = wrong if wrong else modulus
        assert wrong != new_seed
        if shortcut_bits(wrong, len(word)) != word:
            wrong_sign_fires += 1

        rows.append(
            {
                "stage": n,
                "prefix_length": len(word),
                "exclusion_block": "Q" if exclusion == Q else "P",
                "free_bit": int(bool(control(n))),
                "old_seed_bits": old_seed.bit_length(),
                "post_exclusion_seed_bits": excluded_seed.bit_length(),
                "escape_increment_floor_bits": old_length + 1,
                "post_free_seed_bits": new_seed.bit_length(),
                "aligned_mantissa_representative_bits": mantissa_seed.bit_length(),
                "mantissa_modulus_exponent": len(word) - 1,
                "quantitative_escape": True,
            }
        )

    assert wrong_sign_fires == stages
    depths, gaps = parse_depths(word)
    assert set(depths) <= {1, 2}
    assert set(gaps) == {1}
    assert depths.count(1) == 4 * stages
    assert depths.count(2) == 14 * stages
    assert len(word) == 50 * stages
    return {
        "control": control_name,
        "stages": stages,
        "rows": rows,
        "final_prefix_length": len(word),
        "final_least_seed_bits": least_seed(word)[0].bit_length(),
        "final_aligned_mantissa_representative_bits": (
            (least_seed(word)[0] + 1) // 2
        ).bit_length(),
        "depth_one_count": depths.count(1),
        "depth_two_count": depths.count(2),
        "wrong_sign_mutation_fires": wrong_sign_fires,
    }


def thue_morse(n: int) -> int:
    return n.bit_count() & 1


def paperfold_like(n: int) -> int:
    # A second deterministic nonperiodic control prefix for implementation
    # diversity; nonperiodicity is not inferred from this finite run.
    m = n + 1
    odd_part = m >> ((m & -m).bit_length() - 1)
    return int(odd_part % 4 == 1)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stages", type=int, default=120)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("diagonal_escape_results.json"),
    )
    args = parser.parse_args()
    assert args.stages >= 1
    assert len(P) == len(Q) == 25 and P != Q
    assert 2**25 < 3**16

    p_depths, p_gaps = parse_depths(P)
    q_depths, q_gaps = parse_depths(Q)
    assert sorted(p_depths) == sorted(q_depths) == [1, 1] + [2] * 7
    assert p_gaps == q_gaps == [1] * 9

    coordinate_words = 0
    for macro_count in range(1, 7):
        for choices in product((P, Q), repeat=macro_count):
            word = "".join(choices)
            shortcut_seed, _ = least_seed(word)
            depths, gaps = parse_depths(word)
            h, mantissa_seed = mantissa_cylinder(
                depths, gaps, len(depths) - 1
            )
            assert h == len(word) - 2
            assert mantissa_seed == (shortcut_seed + 1) // 2
            coordinate_words += 1
    assert coordinate_words == 126

    controls = {
        "thue_morse": thue_morse,
        "complement_thue_morse": lambda n: 1 - thue_morse(n),
        "paperfold_like": paperfold_like,
    }
    reports = {
        name: construct(name, control, args.stages)
        for name, control in controls.items()
    }
    result = {
        "result": "PASS",
        "arithmetic": "exact Python integers only",
        "macroblocks": {
            "P": P,
            "Q": Q,
            "length": 25,
            "depth_multiset": [1, 1] + [2] * 7,
            "all_zero_gaps": 1,
            "NT_macro_certificate": "2^25 < 3^16",
            "exhaustive_coordinate_words_through_6_macros": coordinate_words,
        },
        "controls": reports,
        "proved_by_written_induction": (
            "for every infinite control, each exclusion block strictly "
            "raises the least nested-cylinder representative"
        ),
        "finite_scope": (
            f"the executable check covers {len(controls)} controls through "
            f"{args.stages} exclusion stages each"
        ),
        "mutation": {
            "claim": "the positive affine-carry residue realizes the plus parity prefix",
            "status": "FIRED",
            "count": sum(
                report["wrong_sign_mutation_fires"]
                for report in reports.values()
            ),
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        "PASS diagonal escape: "
        f"{len(controls)} controls x {args.stages} quantitative cylinder escapes"
    )
    print(
        "PASS macro grammar: P,Q length 25; each has depths "
        "{1,1,2,2,2,2,2,2,2} and gap one"
    )
    print(
        "PASS exact coordinate weld: aligned mantissa representative "
        "equals (shortcut representative + 1)/2 at every stage and on "
        f"{coordinate_words} exhaustive macro words"
    )
    print(
        "PASS wrong-sign mutation fired "
        f"{result['mutation']['count']} times"
    )
    print(f"PASS wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
