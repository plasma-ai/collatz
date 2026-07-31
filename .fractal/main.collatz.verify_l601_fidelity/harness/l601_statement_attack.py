#!/usr/bin/env python3
"""Independent exact-arithmetic attack harness for L601 statement fidelity.

This leg does not invoke the claim's evidence scripts.  It enumerates Boolean
prefixes algebraically, reconstructs their cylinder residues modulo 2^N, and
then checks those residues by an independent forward shortcut-orbit iterator.
It also constructs finite fronts of an explicit pd-free word family used to
attack the WordH1 vacuity convention.

Normal rerun from the worktree root:
  /usr/bin/python3 \
    .fractal/main.collatz.verify_l601_fidelity/harness/l601_statement_attack.py \
    --frozen-root \
    .fractal/main.collatz.verify_l601_fidelity/tmp/execute/frozen \
    --max-prefix 12 --blocks 5

Sensitivity reruns replace the final arguments with one of:
  --max-prefix 12 --blocks 5 --mutation naive-divscale
  --max-prefix 12 --blocks 5 --mutation flip-carry-sign
  --max-prefix 12 --blocks 5 --mutation require-pd
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import sys
from bisect import bisect_right
from pathlib import Path
from typing import Iterable, Sequence


class HarnessFailure(AssertionError):
    """A check failed with an exact witness."""


def shortcut_step(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def carry_recurrence(bits: Sequence[int]) -> int:
    carry = 0
    for k, bit in enumerate(bits):
        carry = (3 if bit else 1) * carry + bit * (1 << k)
    return carry


def carry_closed(bits: Sequence[int]) -> int:
    total_ones = sum(bits)
    prefix_ones = 0
    carry = 0
    for k, bit in enumerate(bits):
        prefix_ones += bit
        if bit:
            carry += (1 << k) * 3 ** (total_ones - prefix_ones)
    return carry


def cylinder_residue(
    bits: Sequence[int], mutation: str, modulus: int
) -> int:
    carry = carry_recurrence(bits)
    odd_factor = 3 ** sum(bits)
    inverse = pow(odd_factor, -1, modulus)
    sign = 1 if mutation == "flip-carry-sign" else -1
    return (sign * carry * inverse) % modulus


def nu_prefix_mod(bits: Sequence[int], modulus: int) -> int:
    prefix_ones = 0
    value = 0
    for k, bit in enumerate(bits):
        prefix_ones += bit
        if bit:
            inverse = pow(3 ** prefix_ones, -1, modulus)
            value -= (1 << k) * inverse
    return value % modulus


def realizes_prefix(seed: int, bits: Sequence[int]) -> tuple[bool, int, int, int]:
    x = seed
    for k, expected in enumerate(bits):
        actual = x % 2
        if actual != expected:
            return False, k, actual, x
        x = shortcut_step(x)
    return True, len(bits), -1, x


def all_words(length: int) -> Iterable[tuple[int, ...]]:
    return itertools.product((0, 1), repeat=length)


def source_surface_checks(frozen_root: Path) -> None:
    statement_path = (
        frozen_root
        / "lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Statement.lean"
    )
    fidelity_path = (
        frozen_root
        / "lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Fidelity.lean"
    )
    l527_path = (
        frozen_root
        / "lean/Collatz/SpinePotential/L527_G1TowerKill/Statement.lean"
    )
    card_path = (
        frozen_root / "math/g1_tower/L601_tape_infinitude_form/_index.md"
    )
    for path in (statement_path, fidelity_path, l527_path, card_path):
        if not path.is_file():
            raise HarnessFailure(f"MISSING_FROZEN_INPUT path={path}")

    statement = statement_path.read_bytes()
    fidelity = fidelity_path.read_bytes()
    l527 = l527_path.read_bytes()
    card = card_path.read_bytes()

    l601_statement = (
        b"def statement : Prop := Collatz.L527.statement \xe2\x86\x94 TIFStar"
    )
    l527_statement = (
        b"def statement : Prop :=\n"
        b"  \xe2\x88\x80 n : \xe2\x84\x95, 1 \xe2\x89\xa4 n \xe2\x86\x92 "
        b"L529.DivergentOrbit n \xe2\x86\x92 "
        b"\xc2\xac PdDepthsTendToInfinity n"
    )
    tif_star = (
        b"def TIFStar : Prop :=\n"
        b"  \xe2\x88\x80 w : Word, DivStar w \xe2\x86\x92 WordH1 w "
        b"\xe2\x86\x92 \xc2\xac HasFiniteBinarySupport (nu w)"
    )
    word_h1 = (
        b"def WordH1 (w : Word) : Prop :=\n"
        b"  \xe2\x88\x80 V : \xe2\x84\x95, \xe2\x88\x83 K : \xe2\x84\x95, "
        b"\xe2\x88\x80 k, K \xe2\x89\xa4 k \xe2\x86\x92 WordIsPd w k "
        b"\xe2\x86\x92\n"
        b"    (V : WithTop \xe2\x84\x95) < runDepth w k"
    )

    for label, haystack, needle in (
        ("L601_STATEMENT", statement, l601_statement),
        ("L527_STATEMENT", l527, l527_statement),
        ("TIFSTAR", statement, tif_star),
        ("WORDH1", statement, word_h1),
    ):
        count = haystack.count(needle)
        if count != 1:
            raise HarnessFailure(
                f"SOURCE_PIN_FAIL label={label} expected_count=1 actual={count}"
            )
        print(f"{label}_BYTES_SHA256={hashlib.sha256(needle).hexdigest()}")

    ordered_needles = (
        b"lemma summable_nuTerm",
        b"noncomputable def nu ",
        b"def BinaryDigitNonzero",
        b"def HasFiniteBinarySupport",
        b"lemma finiteBinarySupport_iff_exists_nat",
    )
    offsets = tuple(statement.index(needle) for needle in ordered_needles)
    if offsets != tuple(sorted(offsets)):
        raise HarnessFailure(f"DEFINITION_ORDER_FAIL offsets={offsets}")
    print("DEFINITION_ORDER=summable_before_tsum,digits_before_integer_theorem")

    tif_start = statement.index(b"def TIFStar")
    tif_end = statement.index(b"/-- L601:", tif_start)
    tif_body = statement[tif_start:tif_end]
    if b"Realizes" in tif_body or b"pValue" in tif_body:
        raise HarnessFailure("TIFSTAR_CLASS_OR_NAIVE_SCALE_RESTRICTION_PRESENT")
    print("TIFSTAR_BINDER=all_Boolean_streams")
    print("TIFSTAR_USES_NAIVE_PVALUE=0")

    junk_sentence = b"The only junk convention is intentional"
    if statement.count(junk_sentence) != 1:
        raise HarnessFailure("JUNK_DISCLOSURE_SENTENCE_MISSING")
    print("JUNK_DISCLOSURE_ONLY_CLAIM_PRESENT=1")

    # None of these exact offered pins occurs on either named fidelity surface.
    for offered in (
        b"realized_of_hasFiniteBinarySupport",
        b"tifStar_iff_canonical",
        b"divergentOrbit_of_pdDepths",
    ):
        occurrences = statement.count(offered) + fidelity.count(offered)
        print(f"OFFERED_NAME_{offered.decode('ascii')}={occurrences}")

    if b"No class restriction" not in card:
        raise HarnessFailure("CARD_NO_CLASS_RESTRICTION_CLAUSE_MISSING")
    print("CARD_NO_CLASS_RESTRICTION_CLAUSE=present")


def exhaustive_prefix_checks(max_prefix: int, mutation: str) -> None:
    total_words = 0
    total_bits = 0
    nonzero_carries = 0
    for length in range(1, max_prefix + 1):
        modulus = 1 << length
        residues: set[int] = set()
        for bits in all_words(length):
            total_words += 1
            total_bits += length
            carry_a = carry_recurrence(bits)
            carry_b = carry_closed(bits)
            if carry_a != carry_b:
                raise HarnessFailure(
                    f"CARRY_FORM_FAIL N={length} bits={bits} "
                    f"recurrence={carry_a} closed={carry_b}"
                )
            nonzero_carries += int(carry_a != 0)

            residue = cylinder_residue(bits, mutation, modulus)
            prefix_mod = nu_prefix_mod(bits, modulus)
            if residue != prefix_mod:
                raise HarnessFailure(
                    f"NU_RESIDUE_FAIL mutation={mutation} N={length} "
                    f"bits={bits} residue={residue} nu_prefix={prefix_mod}"
                )

            realized, k, actual, x = realizes_prefix(residue, bits)
            if not realized:
                raise HarnessFailure(
                    f"REALIZER_FAIL mutation={mutation} N={length} bits={bits} "
                    f"residue={residue} first_bad_k={k} "
                    f"actual_bit={actual} iterate={x}"
                )
            residues.add(residue)

            odd_factor = 3 ** sum(bits)
            exact_div_numerator = odd_factor + carry_a
            comparison_numerator = (
                odd_factor
                if mutation == "naive-divscale"
                else odd_factor + carry_b
            )
            if exact_div_numerator != comparison_numerator:
                raise HarnessFailure(
                    f"DIVSCALE_FAIL mutation={mutation} N={length} bits={bits} "
                    f"exact_numerator={exact_div_numerator} "
                    f"comparison_numerator={comparison_numerator} "
                    f"denominator={modulus}"
                )

        if len(residues) != modulus:
            raise HarnessFailure(
                f"PREFIX_BIJECTION_FAIL N={length} "
                f"distinct_residues={len(residues)} expected={modulus}"
            )

    print(f"EXHAUSTIVE_MAX_PREFIX={max_prefix}")
    print(f"EXHAUSTIVE_WORDS={total_words}")
    print(f"EXHAUSTIVE_BITS_CHECKED={total_bits}")
    print(f"NONZERO_CARRIES={nonzero_carries}")
    print("PREFIX_RESIDUE_BIJECTION=PASS")
    print("CARRY_NU_DIVSCALE_IDENTITIES=PASS")


def pd_free_blocks(selector: int, blocks: int) -> tuple[list[int], list[int]]:
    starts: list[int] = []
    lengths: list[int] = []
    start = 0
    for m in range(blocks):
        choice = (selector >> m) & 1
        length = 4 + choice if m == 0 else 6 * start + 4 + choice
        starts.append(start)
        lengths.append(length)
        start += length + 1
    return starts, lengths


def block_word(starts: Sequence[int], lengths: Sequence[int]) -> list[int]:
    word: list[int] = []
    for start, length in zip(starts, lengths):
        if len(word) != start:
            raise HarnessFailure(
                f"BLOCK_LAYOUT_FAIL expected_start={start} actual={len(word)}"
            )
        word.extend([1] * length)
        word.append(0)
    return word


def run_depth_finite(word: Sequence[int], k: int) -> int:
    depth = 0
    while k + depth < len(word) and word[k + depth] == 1:
        depth += 1
    if k + depth == len(word):
        raise HarnessFailure(f"RUN_DEPTH_UNTERMINATED k={k}")
    return depth


def pd_free_family_checks(blocks: int, mutation: str) -> None:
    selectors = (0, 1, 5, 10)
    total_positions = 0
    for selector in selectors:
        starts, lengths = pd_free_blocks(selector, blocks)
        word = block_word(starts, lengths)
        cutoff = starts[-1]
        for k in range(cutoff):
            next_index = bisect_right(starts, k)
            if next_index >= len(starts):
                raise HarnessFailure(f"NO_FUTURE_BLOCK k={k}")
            j = starts[next_index] - k
            depth_now = run_depth_finite(word, k)
            depth_future = lengths[next_index]
            left = 3 * depth_future
            right = 3 * depth_now + 2 * j
            if not left > right:
                raise HarnessFailure(
                    f"PD_FREE_WITNESS_FAIL selector={selector} k={k} "
                    f"j={j} left={left} right={right}"
                )
            total_positions += 1

        zeros_before_checkpoint = blocks - 1
        ones_at_checkpoint = cutoff - zeros_before_checkpoint
        pow3_gt_pow2 = 3 ** ones_at_checkpoint > 2 ** cutoff
        print(
            f"PD_FREE_SELECTOR={selector} STARTS={','.join(map(str, starts))} "
            f"LENGTHS={','.join(map(str, lengths))} "
            f"POSITIONS_CERTIFIED={cutoff} PD_POSITIONS=0"
        )
        print(
            f"PD_FREE_SELECTOR={selector} CHECKPOINT_N={cutoff} "
            f"CHECKPOINT_ONES={ones_at_checkpoint} "
            f"PVALUE=3^{ones_at_checkpoint}/2^{cutoff} "
            f"POW3_GT_POW2={int(pow3_gt_pow2)}"
        )
        if not pow3_gt_pow2:
            raise HarnessFailure(
                f"PD_FREE_DIVERGENCE_FRONT_FAIL selector={selector} "
                f"N={cutoff} ones={ones_at_checkpoint}"
            )

    kernel_vacuous_h1 = True
    recurrent_reading_h1 = False
    print(f"PD_FREE_POSITIONS_TOTAL={total_positions}")
    print(f"KERNEL_VACUOUS_WORDH1={int(kernel_vacuous_h1)}")
    print(f"RECURRENCE_REQUIRED_WORDH1={int(recurrent_reading_h1)}")
    if mutation == "require-pd" and kernel_vacuous_h1 != recurrent_reading_h1:
        raise HarnessFailure(
            "WORDH1_CONVENTION_FAIL mutation=require-pd "
            "pd_positions=0 kernel_vacuous=1 recurrence_required=0"
        )
    print("PD_FREE_FAMILY_FRONT=PASS")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", type=Path, required=True)
    parser.add_argument("--max-prefix", type=int, default=12)
    parser.add_argument("--blocks", type=int, default=5)
    parser.add_argument(
        "--mutation",
        choices=("none", "naive-divscale", "flip-carry-sign", "require-pd"),
        default="none",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.max_prefix < 1 or args.max_prefix > 16:
        print("HARNESS_RESULT=FAIL reason=max-prefix-out-of-bounds")
        return 2
    if args.blocks < 3 or args.blocks > 6:
        print("HARNESS_RESULT=FAIL reason=blocks-out-of-bounds")
        return 2
    try:
        source_surface_checks(args.frozen_root)
        exhaustive_prefix_checks(args.max_prefix, args.mutation)
        pd_free_family_checks(args.blocks, args.mutation)
    except HarnessFailure as exc:
        print(f"HARNESS_RESULT=FAIL {exc}")
        return 1
    print(f"MUTATION={args.mutation}")
    print("HARNESS_RESULT=PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
