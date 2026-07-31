#!/usr/bin/env python3
"""Fresh adversarial surface check of L614.

The author harness starts from the composed hop congruence and raw-replays a
few long integer prefixes.  This leg instead builds the infinite word
symbolically, computes inverse-cylinder residues with the closed carry
formula, and audits the quantifiers connecting finite realizers to the two
global tail predicates.  Exact integer arithmetic is used throughout.
"""

from __future__ import annotations

import argparse
import io
import subprocess
import tarfile
from pathlib import Path


PIN = "879fe71bb18eb0f708ab72ddedf2da16f55613b9"
INDEX = "math/g1_tower/L614_supply_side_positional_saturation/_index.md"
PROOF = "math/g1_tower/L614_supply_side_positional_saturation/_proof.md"


def archived(root: Path) -> dict[str, str]:
    proc = subprocess.run(
        ["git", "archive", "--format=tar", PIN, INDEX, PROOF],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
    )
    out: dict[str, str] = {}
    with tarfile.open(fileobj=io.BytesIO(proc.stdout), mode="r:") as archive:
        for name in (INDEX, PROOF):
            member = archive.extractfile(name)
            assert member is not None
            out[name] = member.read().decode()
    return out


def depths(d0: int, blocks: int, variant: bool) -> list[int]:
    out = [d0]
    for _ in range(blocks - 1):
        d = out[-1]
        out.append((3 * d + 1) // 2 if variant else d + 1)
    return out


def word_from_depths(ds: list[int]) -> tuple[int, ...]:
    return tuple(bit for d in ds for bit in ([1] * d + [0]))


def carry_residue(word: tuple[int, ...], sign: int = -1) -> int:
    carry = 0
    odd_count = 0
    for k, bit in enumerate(word):
        carry = (3 if bit else 1) * carry + (1 << k if bit else 0)
        odd_count += bit
    modulus = 1 << len(word)
    return sign * carry * pow(pow(3, odd_count, modulus), -1, modulus) % modulus


def orbit_word(seed: int, length: int) -> tuple[int, ...]:
    out: list[int] = []
    x = seed
    for _ in range(length):
        bit = x & 1
        out.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return tuple(out)


def audit_ray(d0: int, blocks: int, variant: bool) -> int:
    ds = depths(d0, blocks, variant)
    positions = [0]
    for d in ds[:-1]:
        positions.append(positions[-1] + d + 1)
    scores = [3 * d - 2 * r for d, r in zip(ds, positions)]
    assert all(scores[i + 1] < scores[i] for i in range(blocks - 1))
    checks = 0
    for i in range(blocks - 1):
        q = 3 * ds[i + 1] - 2
        assert q > 0 and q <= 5 * ds[i]
        assert scores[i] - scores[i + 1] == 5 * ds[i] - q
        assert (1 << (ds[i + 1] + 1)) < 3 ** ds[i]
        checks += 1
    return checks


def audit_quantifier_splice() -> tuple[int, int, int]:
    # Use four blocks to define a finite cylinder and inspect the next letter.
    target = word_from_depths(depths(4, 5, False))
    prefix_length = sum(d + 1 for d in depths(4, 4, False))
    prefix = target[:prefix_length]
    residue = carry_residue(prefix)
    modulus = 1 << prefix_length
    assert orbit_word(residue, prefix_length) == prefix

    # The two lifts have the same first L letters and opposite (L+1)-st
    # letters.  Select the lift which explicitly leaves the infinite target.
    lifts = [residue, residue + modulus]
    lifted_words = [orbit_word(seed, prefix_length + 1) for seed in lifts]
    assert all(word[:prefix_length] == prefix for word in lifted_words)
    assert lifted_words[0][prefix_length] != lifted_words[1][prefix_length]
    mismatch_bit = next(
        bit
        for bit, word in enumerate(lifted_words)
        if word[prefix_length] != target[prefix_length]
    )

    # Add an even multiple of 2^L: arbitrarily high realizers with the same
    # deliberately wrong next letter remain available.
    floor = 10**30
    seed = lifts[mismatch_bit]
    if seed <= floor:
        step = 2 * modulus
        seed += ((floor - seed) // step + 1) * step
    realized = orbit_word(seed, prefix_length + 1)
    assert seed > floor
    assert realized[:prefix_length] == prefix
    assert realized[prefix_length] != target[prefix_length]
    return prefix_length, seed, target[prefix_length]


def audit_boundaries() -> tuple[int, tuple[int, int]]:
    checks = 0
    first_wrong: tuple[int, int] | None = None
    for exponent in (24, 32, 40):
        for offset in (1, 3, 5):
            seed = (1 << exponent) - offset
            word = orbit_word(seed, exponent)
            assert carry_residue(word) == seed
            wrong = carry_residue(word, sign=1)
            if orbit_word(wrong, exponent) != word and first_wrong is None:
                first_wrong = (exponent, offset)
            checks += 1
    assert first_wrong is not None
    return checks, first_wrong


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    files = archived(args.root.resolve())
    index, proof = files[INDEX], files[PROOF]

    # The filed proof contains both sides of the unresolved quantifier bridge.
    assert "For every W >= 1 and every bank floor" in index
    assert "whether its 2-adic seed nu(w) is a non-negative rational integer" in index
    assert "which is open" in index
    assert "Take (e)'s realization of the first `W" in proof
    assert "tail inputs are true of `w` itself" in proof

    linear_checks = audit_ray(4, 96, False)
    variant_checks = audit_ray(18, 24, True)
    prefix_length, escaping_seed, next_target = audit_quantifier_splice()
    boundary_checks, first_wrong = audit_boundaries()

    # Boundary mutations for the bank inequality.
    assert not ((1 << (3 + 2)) < 3**3)  # linear d0=3 fails.
    assert not ((1 << (((3 * 17 + 1) // 2) + 1)) < 3**17)

    print(
        f"PASS symbolic rays: linear_hops={linear_checks} "
        f"variant_hops={variant_checks}"
    )
    print(
        "PROOF_GAP finite/global quantifier splice: clause (e) proves "
        "forall W forall M exists n realizing W blocks, but the corollary "
        "uses the global DIV* and H1 of w on that n"
    )
    print(
        f"WITNESS finite realizer leaves w at next letter: prefix_length="
        f"{prefix_length} seed>{10**30} is {escaping_seed}; "
        f"target_next={next_target}"
    )
    print(
        "The page itself records that integrality of nu(w), exactly the "
        "missing single full positive-integer realization, is open"
    )
    print(
        f"PASS standing boundary controls={boundary_checks}; wrong-sign "
        f"first failure=2^{first_wrong[0]}-{first_wrong[1]}"
    )
    print(
        "FAILING_INPUTS: exchange forall-W/exists-n to exists-n/forall-W; "
        "linear d0=3; variant d0=17; wrong carry sign on "
        f"2^{first_wrong[0]}-{first_wrong[1]}"
    )
    print("CHECKS=4 EXPECTED_PROOF_GAPS=1 FAILURES=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
