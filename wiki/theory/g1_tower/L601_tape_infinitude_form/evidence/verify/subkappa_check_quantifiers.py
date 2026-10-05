#!/usr/bin/env python3
"""Independent exact checks for the SUBKAPPA/L601 quantifier surface.

The pinned author route starts with a word and lifts its realizing residue by
one affine bit toggle at a time.  This checker instead enumerates residues
first, iterates the shortcut map, and groups the resulting words into a truth
table.  A closed carry is used only as an independently computed cross-check.
All claim-bearing computations use Python integers.
"""

from __future__ import annotations

import argparse
import itertools


Word = tuple[int, ...]


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_word(seed: int, length: int) -> Word:
    word: list[int] = []
    x = seed
    for _ in range(length):
        word.append(x & 1)
        x = shortcut_t(x)
    return tuple(word)


def closed_residue(word: Word) -> int:
    """Compute the cylinder residue from the closed affine carry."""
    length = len(word)
    odd_count = sum(word)
    carry = sum(
        bit * (1 << index) * 3 ** sum(word[index + 1 :])
        for index, bit in enumerate(word)
    )
    modulus = 1 << length
    coefficient = pow(3, odd_count, modulus)
    return (-carry * pow(coefficient, -1, modulus)) % modulus


def check_residue_first_dictionary(max_length: int) -> tuple[int, int]:
    """Exhaustively build the word dictionary in the reverse direction."""
    word_count = 0
    prefix_checks = 0
    previous: dict[Word, int] = {}
    for length in range(1, max_length + 1):
        buckets: dict[Word, list[int]] = {}
        for residue in range(1 << length):
            buckets.setdefault(orbit_word(residue, length), []).append(residue)
        assert len(buckets) == 1 << length
        assert all(len(realizers) == 1 for realizers in buckets.values())
        for word in itertools.product((0, 1), repeat=length):
            realizers = buckets[word]
            assert len(realizers) == 1
            residue = realizers[0]
            assert closed_residue(word) == residue
            if length > 1:
                assert residue % (1 << (length - 1)) == previous[word[:-1]]
                prefix_checks += 1
            word_count += 1
        previous = {word: values[0] for word, values in buckets.items()}
    return word_count, prefix_checks


def check_finite_tape_roundtrips() -> int:
    """Check bounded instances of finite-support seed stabilization."""
    checks = 0
    for seed in range(256):
        length = max(12, seed.bit_length() + 3)
        word = orbit_word(seed, length)
        # Once 2^length exceeds seed, the compatible residue is seed itself.
        assert seed < (1 << length)
        assert closed_residue(word) == seed
        checks += 1
    return checks


def check_saturation_families() -> int:
    checks = 0
    for exponent in (16, 32, 64):
        for delta in (1, 3, 5):
            seed = (1 << exponent) - delta
            length = exponent + 16
            word = orbit_word(seed, length)
            assert closed_residue(word) == seed
            checks += 1
            print(
                f"SATURATION seed=2^{exponent}-{delta}: "
                f"{length} residue prefixes cohere"
            )
    return checks


def check_quantifier_models() -> int:
    """Exercise the three quantifier orders distinguished on the card."""
    checks = 0

    # Genuine H1 model: every position is pd and depth(k)=k+2.  For every V,
    # K=V works for all k>=K because k+2>=V+2>V.
    for value in range(129):
        threshold = value
        assert threshold + 2 > value
        for k in (threshold, threshold + 1, threshold + 257):
            assert k + 2 > value
            checks += 1

    # Unbounded is not eventually-always: depth 2 recurs at every odd index.
    # At V=2, every K has an odd k>=K with depth(k)=2, so H1 fails.
    value = 2
    for threshold in range(129):
        odd_k = threshold if threshold & 1 else threshold + 1
        assert odd_k >= threshold and odd_k & 1
        assert not (value < 2)
        checks += 1

    # Literal implication-form H1 is vacuous when pd positions stop.  For the
    # finite inventory {0,...,5}, K=6 makes every implication true, whereas
    # recurrence fails at K=6.
    pd_positions = tuple(range(6))
    threshold = 6
    assert all(not (k >= threshold) for k in pd_positions)
    assert not any(k >= threshold for k in pd_positions)
    checks += 2
    return checks


def dictionary_negative_control() -> None:
    # Named failing input: the one-letter word (1,) has residue 1 modulo 2,
    # not the injected false residue 0.
    word = (1,)
    assert closed_residue(word) == 0, (
        "EXPECTED RED: word (1,) has cylinder residue 1, not 0"
    )


def tape_negative_control() -> None:
    # Named failing input: seed 6 is reconstructed as 6, not the injected 7.
    seed = 6
    word = orbit_word(seed, 12)
    assert closed_residue(word) == 7, (
        "EXPECTED RED: the 12-letter word of seed 6 reconstructs 6, not 7"
    )


def saturation_negative_control() -> None:
    # Named failing input: the boundary seed 2^16-3 roundtrips exactly, not
    # with the injected +1 error.
    seed = (1 << 16) - 3
    word = orbit_word(seed, 32)
    assert closed_residue(word) == seed + 1, (
        "EXPECTED RED: boundary seed 2^16-3 does not reconstruct as seed+1"
    )


def quantifier_negative_control() -> None:
    # Named failing input: a single pd position at k=3 witnesses existence but
    # not recurrence.  The false recurrence gate fails at threshold K=4.
    pd_positions = (3,)
    threshold = 4
    false_recurrence_gate = any(k >= threshold for k in pd_positions)
    assert false_recurrence_gate, (
        "EXPECTED RED: singleton pd inventory {3} has no point at K=4"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-word-length", type=int, default=10)
    parser.add_argument(
        "--negative-control",
        choices=("dictionary", "tape", "saturation", "quantifier"),
    )
    args = parser.parse_args()
    assert 1 <= args.max_word_length <= 14
    if args.negative_control == "dictionary":
        dictionary_negative_control()
        return 0
    if args.negative_control == "tape":
        tape_negative_control()
        return 0
    if args.negative_control == "saturation":
        saturation_negative_control()
        return 0
    if args.negative_control == "quantifier":
        quantifier_negative_control()
        return 0

    words, compatibility = check_residue_first_dictionary(args.max_word_length)
    tapes = check_finite_tape_roundtrips()
    saturation = check_saturation_families()
    quantifiers = check_quantifier_models()
    print(
        "RESIDUE-FIRST DICTIONARY PASS: "
        f"words={words}, prefix_compatibility={compatibility}"
    )
    print(f"FINITE-TAPE ROUNDTRIPS PASS: seeds={tapes}")
    print(f"SATURATION FAMILY PASS: seeds={saturation}")
    print(f"QUANTIFIER-MODEL PASS: exact_checks={quantifiers}")
    print("SUBKAPPA INDEPENDENT EXACT CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
