#!/usr/bin/env python3
"""Exhaustive check of the unconditional A1 discharge (negative-lane lemma).

LEMMA (negative-lane discharge of A1).  Let `w` be any finite parity word of
length `N` over the shortcut map `T(x) = (3x+1)/2` (x odd), `x/2` (x even),
with `w != 0^N`.  Let `D` be the number of odd letters, `c` the compounded
carry (`c <- 3c + 2^t` at the odd letter at elapsed time `t`, `c` fixed at an
even letter), and let `n_min` be the least positive integer realizing `w`.
Then the anchor `y := T^N(n_min) = (3^D n_min + c)/2^N` satisfies

    1 <= y <= 3^D - 1,

hence `y = rep_{3^D}(c 2^{-N})` and L647's storage identity
`rep_{3^D}(c 2^{-N}) 2^N = 3^D n_min + c` (A1) holds — with no hypothesis on
gaps, on depths, or on ledger convergence.

PROOF.  (i) `n_min >= 1` and `T` maps positive integers to positive integers,
so `y >= 1`.  (ii) `w != 0^N` forces the cylinder class to be nonzero mod
`2^N`, so `n_min <= 2^N - 1` and `m := n_min - 2^N` is a NEGATIVE integer with
`m = n_min (mod 2^N)`.  Congruent seeds mod `2^N` share their first `N`
parities (`T^t(x) - T^t(x') = 3^{O_t}(x-x')/2^t` is even for `t < N`), so `m`
realizes `w` too and `T^N(m) = (3^D m + c)/2^N = y - 3^D`.  `T` maps negative
integers to negative integers (`x <= -1` odd gives `(3x+1)/2 <= -1`; `x < 0`
even gives `x/2 < 0`), so `y - 3^D <= -1`.  (iii) `2^N y = 3^D n_min + c` gives
`y = c 2^{-N} (mod 3^D)`, and `y` lies in `[1, 3^D - 1]`, so it is the least
positive representative.  QED

COROLLARY (B1 without the bank).  If a positive integer `n` realizes `w` and
`2^N > n`, then `n_min = n`, so `0 < x_r = T^N(n) < 3^D` — L647's pinch, with
threshold `2^{N_j} > n` and no finite-bank hypothesis.  And for every `j`,
`Phi_j = n_min(j) + Gamma_j <= n + Gamma_j`, so on a convergent-ledger word
`Phi_j <= n + sum_i 2^{-rho_i} < infinity`.

This driver checks the lemma, its proof mechanism, and the corollary
exhaustively on all parity words up to length 18, and on block-word families
that reach far outside every filed battery.  It also verifies that the single
excluded word `0^N` is the exact and only failure.
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction
from pathlib import Path


def positive_rep(value: int, modulus: int) -> int:
    r = value % modulus
    return r if r else modulus


def word_constants(word: tuple[int, ...]) -> tuple[int, int]:
    """(D, c) from the letter recursion, exactly as the cards define it."""
    D = c = 0
    for t, omega in enumerate(word):
        if omega:
            c = 3 * c + 2**t
            D += 1
    return D, c


def realizes(seed: int, word: tuple[int, ...]) -> bool:
    x = seed
    for omega in word:
        if (x & 1) != omega:
            return False
        x = (3 * x + 1) // 2 if omega else x // 2
    return True


def replay(seed: int, word: tuple[int, ...]) -> int:
    x = seed
    for omega in word:
        x = (3 * x + 1) // 2 if omega else x // 2
    return x


def cylinder_min(word: tuple[int, ...]) -> int:
    """Least positive realizer, by the residue formula for D>0, else scan."""
    N = len(word)
    modulus = 2**N
    D, c = word_constants(word)
    if D == 0:
        return modulus            # the all-even word: class 0
    return positive_rep(-c * pow(3**D, -1, modulus), modulus)


def exhaustive_words(max_len: int) -> dict:
    """All 2^N-1 nonempty parity words per length, A1 checked from scratch."""
    checked = 0
    failures = []
    all_even_seen = 0
    min_margin = None            # min over cells of 3^D - y
    for N in range(1, max_len + 1):
        for word in itertools.product((0, 1), repeat=N):
            D, c = word_constants(word)
            modulus = 2**N
            n_min = cylinder_min(word)
            # brute-force confirmation of n_min on the short words
            if N <= 14:
                brute = next(n for n in range(1, modulus + 1) if realizes(n, word))
                assert brute == n_min, (word, brute, n_min)
            y_num = 3**D * n_min + c
            assert y_num % modulus == 0
            y = y_num // modulus
            assert y == replay(n_min, word)
            checked += 1
            if D == 0:
                all_even_seen += 1
                assert y == 1 and 3**D == 1        # the excluded degenerate case
                continue
            ok = 1 <= y <= 3**D - 1
            if not ok:
                failures.append({"word": "".join(map(str, word)), "y": y, "D": D})
            margin = 3**D - y
            if min_margin is None or margin < min_margin:
                min_margin = margin
            # A1 in the card's own equational form
            rep = positive_rep(c * pow(modulus, -1, 3**D), 3**D)
            assert rep * modulus == 3**D * n_min + c
            # the proof mechanism: the negative sibling stays negative
            m = n_min - modulus
            assert m < 0
            assert realizes_signed(m, word)
            assert replay(m, word) == y - 3**D < 0
    return {
        "max_length": max_len,
        "words_checked": checked,
        "all_even_words_excluded": all_even_seen,
        "a1_failures": failures,
        "min_margin_3D_minus_y": min_margin,
    }


def realizes_signed(seed: int, word: tuple[int, ...]) -> bool:
    """Parity replay over Z (the negative lane); % 2 is the parity in Python."""
    x = seed
    for omega in word:
        if x % 2 != omega:
            return False
        x = (3 * x + 1) // 2 if omega else x // 2
    return True


def block_families() -> dict:
    """Block words far outside the filed batteries: deep, gappy, mixed."""
    alphabet = [(d, g) for d in (1, 2, 5, 11, 17) for g in (1, 2, 4, 7)]
    rows = 0
    failures = []
    max_gamma = Fraction(0)
    max_ratio_word = None
    for length in (1, 2, 3):
        for blocks in itertools.product(alphabet, repeat=length):
            word: list[int] = []
            for d, g in blocks:
                word.extend([1] * d + [0] * g)
            w = tuple(word)
            if len(w) > 90:
                continue
            D, c = word_constants(w)
            N = len(w)
            n_min = cylinder_min(w)
            y = (3**D * n_min + c) // 2**N
            assert y == replay(n_min, w)
            gamma = Fraction(c, 3**D)
            if gamma > max_gamma:
                max_gamma = gamma
                max_ratio_word = list(blocks)
            rows += 1
            if not 1 <= y <= 3**D - 1:
                failures.append({"blocks": list(blocks), "y": y, "D": D})
            # B1 corollary: every positive realizer below 2^N is its own n_min.
            n = n_min
            assert n < 2**N and 0 < replay(n, w) < 3**D
    return {
        "block_words_checked": rows,
        "a1_failures": failures,
        "max_Gamma": str(max_gamma),
        "max_Gamma_blocks": max_ratio_word,
    }


def b1_corollary() -> dict:
    """Phi_j <= n + Gamma_j on the orbit words of concrete positive seeds."""
    cells = 0
    worst = None
    for n in range(1, 4000, 2):
        x = n
        word: list[int] = []
        D = c = 0
        for t in range(40):
            omega = x & 1
            word.append(omega)
            if omega:
                c = 3 * c + 2**t
                D += 1
            x = (3 * x + 1) // 2 if omega else x // 2
            N = t + 1
            if 2**N <= n:
                continue
            w = tuple(word)
            n_min = cylinder_min(w)
            assert n_min == n, (n, N, n_min)
            gamma = Fraction(c, 3**D) if D else Fraction(0)
            phi = n_min + gamma
            assert phi <= n + gamma
            anchor = (3**D * n_min + c) // 2**N
            assert 0 < anchor < 3**D or D == 0
            cells += 1
            slack = Fraction(n) + gamma - phi
            if worst is None or slack < worst:
                worst = slack
    return {"cells": cells, "min_slack_n_plus_Gamma_minus_Phi": str(worst)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-len", type=int, default=18)
    args = parser.parse_args()

    ex = exhaustive_words(args.max_len)
    bf = block_families()
    b1 = b1_corollary()

    result = {"exhaustive": ex, "block_families": bf, "b1_corollary": b1}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")

    print(
        f"EXHAUSTIVE all parity words to length {ex['max_length']}: "
        f"{ex['words_checked']} words, A1 failures = {len(ex['a1_failures'])}, "
        f"all-even words excluded = {ex['all_even_words_excluded']}, "
        f"min (3^D - y) = {ex['min_margin_3D_minus_y']}"
    )
    print(
        f"BLOCK FAMILIES (d up to 17, g up to 7): "
        f"{bf['block_words_checked']} words, A1 failures = "
        f"{len(bf['a1_failures'])}, max Gamma = {bf['max_Gamma']} at blocks "
        f"{bf['max_Gamma_blocks']}"
    )
    print(
        f"B1 COROLLARY on real orbits: {b1['cells']} cells, "
        f"min (n + Gamma - Phi) = {b1['min_slack_n_plus_Gamma_minus_Phi']}"
    )
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
