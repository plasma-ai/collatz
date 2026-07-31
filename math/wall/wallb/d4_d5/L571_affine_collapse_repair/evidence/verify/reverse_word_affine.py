#!/usr/bin/env python3
"""Reverse-generation attack on L571's affine and word/class clauses.

The author enumerates starts and reads words forward.  This leg instead starts
from every binary word and solves the branch equations backwards modulo 2^s.
It separately attacks the signed affine identity at large positive and negative
odd starts.  Only exact Python integers are used.
"""

from __future__ import annotations

import argparse
import itertools
import subprocess
import sys
from pathlib import Path

PIN = "bfee10d38d829b5326df0e757213070aea9bde8d"
CARD = "math/wall/wallb/d4_d5/L571_affine_collapse_repair/_index.md"
CARD_BLOB = "0fb4e3181dc9ce3c8e545bdd17ad5991765c1661"
QC = tuple((q, c) for q in (3, 5, 9) for c in (-1, 1))
ODD_MODULI = (3, 5, 7, 9, 15, 21)


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0) is undefined")
    n = abs(n)
    return (n & -n).bit_length() - 1


def bind_frozen_artifact(root: Path) -> None:
    got = subprocess.run(
        ["git", "rev-parse", f"{PIN}:{CARD}"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    if got != CARD_BLOB:
        raise AssertionError(f"frozen blob mismatch: got {got}, want {CARD_BLOB}")
    print(f"frozen input: {PIN}:{CARD} -> {got}")


def forward_word(x: int, length: int, q: int, c: int) -> tuple[int, ...]:
    out = []
    for _ in range(length):
        bit = x & 1
        out.append(bit)
        x = (q * x + c) // 2 if bit else x // 2
    return tuple(out)


def reverse_class(word: tuple[int, ...], q: int, c: int) -> int:
    """Solve the branch equations backwards for the unique class mod 2^s."""
    residue = 0  # terminal state modulo 1
    known_bits = 0
    for bit in reversed(word):
        known_bits += 1
        modulus = 1 << known_bits
        if bit == 0:
            residue = (2 * residue) % modulus
        else:
            residue = ((2 * residue - c) * pow(q, -1, modulus)) % modulus
        if residue % 2 != bit:
            raise AssertionError("reverse branch did not recover its parity")
    return residue


def reverse_bijection_attack(max_s: int) -> int:
    checked_words = 0
    for q, c in QC:
        for s in range(1, max_s + 1):
            inverse_map: dict[tuple[int, ...], int] = {}
            for word in itertools.product((0, 1), repeat=s):
                x = reverse_class(word, q, c)
                if forward_word(x, s, q, c) != word:
                    raise AssertionError(
                        f"reverse/forward mismatch q={q},c={c},s={s},word={word}"
                    )
                inverse_map[word] = x
                checked_words += 1
            if len(set(inverse_map.values())) != 1 << s:
                raise AssertionError(f"reverse map not bijective q={q},c={c},s={s}")
            ones = (1,) * s
            predicted = (-c * pow(q - 2, -1, 1 << s)) % (1 << s)
            if inverse_map[ones] != predicted:
                raise AssertionError(
                    f"anchor mismatch q={q},c={c},s={s}: "
                    f"{inverse_map[ones]} != {predicted}"
                )
    # Explicitly reject the predecessor's identical-map mutation at depth 4.
    maps = []
    for q, c in QC:
        maps.append(
            tuple(
                reverse_class(word, q, c)
                for word in itertools.product((0, 1), repeat=4)
            )
        )
    if len(set(maps)) != 6:
        raise AssertionError("the six reverse-generated maps were not distinct")
    return checked_words


def odd_syracuse(n0: int, depth: int, q: int, c: int) -> tuple[list[int], list[int]]:
    terms = [n0]
    valuations: list[int] = []
    n = n0
    for _ in range(depth):
        carry = q * n + c
        a = v2(carry)
        valuations.append(a)
        n = carry // (1 << a)
        if n % 2 == 0:
            raise AssertionError("Syracuse aggregation did not return an odd term")
        terms.append(n)
    return terms, valuations


def affine_attack(depth: int) -> int:
    starts = (
        (1 << 181) + 1,
        (1 << 181) - 1,
        -((1 << 181) + 1),
        -((1 << 181) - 1),
        3**60 + 2,
        -(3**60 + 2),
        1,
        -1,
    )
    checks = 0
    for q, c in QC:
        for n0 in starts:
            terms, vals = odd_syracuse(n0, depth, q, c)
            partial = [0]
            for a in vals:
                partial.append(partial[-1] + a)
            for i, n_i in enumerate(terms):
                carry = c * sum(
                    q ** (i - 1 - j) * (1 << partial[j]) for j in range(i)
                )
                if n_i * (1 << partial[i]) != q**i * n0 + carry:
                    raise AssertionError(
                        f"affine identity failed q={q},c={c},n0={n0},i={i}"
                    )
                for modulus in ODD_MODULI:
                    transported = (
                        (q**i * (n0 % modulus) + carry)
                        * pow(1 << partial[i], -1, modulus)
                    ) % modulus
                    if transported != n_i % modulus:
                        raise AssertionError(
                            f"label transport failed q={q},c={c},M={modulus}"
                        )
                    checks += 1
    return checks


def invariant_label_attack(max_k: int) -> int:
    """Attack the proof's use of the extra odd initial label.

    On CLIMB, choose the fixed odd-branch label -c mod M; on DESC, choose
    label 0.  CRT compatibility is checked explicitly.  These are the slices
    on which a bounded residue-table increment cancels rather than merely being
    equidistributed.
    """
    checks = 0
    for c in (-1, 1):
        for modulus in ODD_MODULI:
            for k in range(1, max_k + 1):
                threshold = k + 8
                two_t = 1 << threshold
                # Solve x == -1 (primary) or +1 (twin) mod 2^T and
                # x == -c mod M by a bounded CRT scan in the AP parameter.
                climb_anchor = -c
                base = -c  # v2(x+c) deep for the corresponding sign
                found = None
                # Use one complete parameter block strictly above zero, not the
                # formal negative fixed point itself.
                for w in range(modulus, 2 * modulus):
                    x = base + two_t * w
                    if x % modulus == climb_anchor % modulus:
                        found = x
                        break
                if found is None:
                    raise AssertionError("CRT slice unexpectedly empty")
                x = found
                for _ in range(k):
                    if x % 2 == 0:
                        raise AssertionError("climb slice left the odd branch")
                    x = (3 * x + c) // 2
                if x % modulus != climb_anchor % modulus:
                    raise AssertionError(
                        f"climb label not invariant c={c},M={modulus},K={k}"
                    )

                # DESC label 0 is fixed under even divisions modulo odd M.
                x = (1 << threshold) * modulus
                start_label = x % modulus
                for _ in range(k):
                    if x % 2:
                        raise AssertionError("DESC slice left the even branch")
                    x //= 2
                if start_label != 0 or x % modulus != 0:
                    raise AssertionError("DESC zero label not invariant")
                checks += 2
    return checks


def mutation_sensitivity() -> None:
    word = (1, 1, 1, 1)
    actual = reverse_class(word, 3, 1)
    wrong_sign_anchor = (pow(3 - 2, -1, 16)) % 16
    if actual == wrong_sign_anchor:
        raise AssertionError("anchor-sign mutation sentinel did not differ")
    # At i=1, replacing +c by -c changes the affine right side by 2c.
    n0, q, c = 5, 3, 1
    n1 = (q * n0 + c) // (1 << v2(q * n0 + c))
    a = v2(q * n0 + c)
    wrong_rhs = q * n0 - c
    if n1 * (1 << a) == wrong_rhs:
        raise AssertionError("affine-sign mutation sentinel did not differ")
    print(
        f"failing inputs named: all-ones anchor sign flip gives "
        f"{wrong_sign_anchor} (want {actual}); affine carry sign flip gives "
        f"{wrong_rhs} (want {q*n0+c})"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--max-s", type=int, required=True)
    parser.add_argument("--depth", type=int, required=True)
    parser.add_argument("--max-k", type=int, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not 1 <= args.max_s <= 18:
        raise SystemExit("--max-s must lie in [1,18]")
    if not 1 <= args.depth <= 64:
        raise SystemExit("--depth must lie in [1,64]")
    if not 1 <= args.max_k <= 12:
        raise SystemExit("--max-k must lie in [1,12]")
    bind_frozen_artifact(args.root.resolve())
    words = reverse_bijection_attack(args.max_s)
    affine_checks = affine_attack(args.depth)
    invariant_checks = invariant_label_attack(args.max_k)
    mutation_sensitivity()
    print(
        f"reverse/affine PASS: {words} reverse-generated words through "
        f"s={args.max_s}; {affine_checks} signed affine/label checks at "
        f"depth {args.depth}; {invariant_checks} invariant odd-label slices "
        f"through K={args.max_k}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
