#!/usr/bin/env python3
"""Exact guard for the repaired KAPPA target orientation.

The output destination is positional and defaults beside this script.  The
``--flip-target-sign`` input deliberately reinstates the refuted sign and must
exit nonzero.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def cylinder(seed: int, depth: int) -> tuple[str, int, int, int]:
    x = seed
    carry = 0
    ones = 0
    bits: list[str] = []
    for index in range(depth):
        odd = x & 1
        bits.append(str(odd))
        if odd:
            carry = 3 * carry + (1 << index)
            ones += 1
            x = (3 * x + 1) // 2
        else:
            x //= 2
    return "".join(bits), ones, carry, x


def run(page: Path, depth: int, flip: bool) -> tuple[dict[str, object], int]:
    text = page.read_text(encoding="utf-8")
    required = (
        "target is `ν(w) = n ∈ Z_{>0}`",
        "opposite-sign completion class",
        "opposite-sign completion condition `B = m ∈ Z_{≥0}`",
        "**(VI) The price (conditional; tier 0).**",
    )
    forbidden = "the target is `−ν(w)`, and the enemy's demand"
    face_ok = all(item in text for item in required) and forbidden not in text

    modulus = 1 << depth
    words: set[str] = set()
    affine_failures = 0
    corrected_failures = 0
    flipped_failures = 0
    for seed in range(modulus):
        word, ones, carry, iterate = cylinder(seed, depth)
        words.add(word)
        if 3**ones * seed + carry != modulus * iterate:
            affine_failures += 1
        s_residue = carry * pow(3**ones, -1, modulus) % modulus
        nu_residue = (-s_residue) % modulus
        if (s_residue + seed) % modulus or nu_residue != seed:
            corrected_failures += 1
        if s_residue != seed:
            flipped_failures += 1

    _, ones1, carry1, _ = cylinder(1, depth)
    s1 = carry1 * pow(3**ones1, -1, modulus) % modulus
    nu1 = (-s1) % modulus
    seed_one_ok = (nu1, s1) == (1, modulus - 1)
    bijective = len(words) == modulus
    mutation_fires = flipped_failures > 0 and seed_one_ok
    result = {
        "result": "PASS" if face_ok and not affine_failures and not corrected_failures and bijective and mutation_fires else "FAIL",
        "scope": "finite exact regression for the repaired statement; the universal proof is on the page",
        "page": str(page),
        "depth": depth,
        "face_literals_ok": face_ok,
        "affine_failures": affine_failures,
        "corrected_target_failures": corrected_failures,
        "parity_words": len(words),
        "seed_1": {"nu": nu1, "positive_partial_sum_residue": s1},
        "flip_target_sign_failures": flipped_failures,
        "mutation_fires": mutation_fires,
    }
    if flip:
        result["result"] = "EXPECTED_MUTATION_CAUGHT" if mutation_fires else "MUTATION_MISSED"
        return result, 1 if mutation_fires else 0
    return result, 0 if result["result"] == "PASS" else 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?", type=Path, default=HERE / "wave7_repair_guard.json")
    parser.add_argument("--page", type=Path, default=HERE.parent / "_index.md")
    parser.add_argument("--depth", type=int, default=12)
    parser.add_argument("--flip-target-sign", action="store_true")
    args = parser.parse_args()
    if not (2 <= args.depth <= 16):
        parser.error("--depth must lie in [2,16]")
    result, status = run(args.page.resolve(), args.depth, args.flip_target_sign)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"KAPPA_REPAIR_GUARD {result['result']} output={args.output}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
