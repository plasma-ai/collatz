#!/usr/bin/env python3
"""Language-wide and reverse-2-adic attack on L584 Theorem U/U'.

The author's intercept leg samples six Decimal intercepts.  This leg instead
enumerates the complete finite Sturmian factor language from one exact
integer-generated shift (n+1 factors at length n), checks containment for every
factor at the bounded rungs, audits every affine carry term on all short
factors, and constructs the unique parity residue backwards from the terminal
mod-1 class.  It also exhibits the statement's inconsistent Lambda/window
numbers.  No target code and no floating point are used.
"""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

PIN = "bfee10d38d829b5326df0e757213070aea9bde8d"
TARGET = "math/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index.md"
TARGET_BLOB = "2bfa9911735c9590103019a367bfb8341481c186"

# (h,q,h',q',h'')
RUNGS = [
    (3, 2, 8, 5, 19),
    (19, 12, 65, 41, 84),
    (84, 53, 485, 306, 1054),
    (1054, 665, 24727, 15601, 50508),
]


def bind(root: Path) -> None:
    got = subprocess.run(
        ["git", "rev-parse", f"{PIN}:{TARGET}"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    if got != TARGET_BLOB:
        raise AssertionError(f"frozen L584 card mismatch: got {got}, want {TARGET_BLOB}")
    print(f"PASS frozen input: {PIN}:{TARGET} -> {got}")


def canonical_word(length: int) -> bytes:
    """Exact W, generated as a power race rather than with Decimal beta."""
    result = bytearray(length)
    pow2 = 1
    pow3 = 1
    for n in range(length):
        pow2 <<= 1
        if 3 * pow3 <= pow2:
            pow3 *= 3
            result[n] = 1
    return bytes(result)


def factor_language(word: bytes, length: int, scan_limit: int) -> set[bytes]:
    if scan_limit + length > len(word):
        raise AssertionError("word horizon is shorter than declared scan")
    factors = {word[s : s + length] for s in range(scan_limit + 1)}
    # Morse--Hedlund complexity is n+1 for a Sturmian word.  Equality certifies
    # that this bounded scan has found the complete length-n language.
    if len(factors) != length + 1:
        raise AssertionError(
            f"only {len(factors)}/{length + 1} length-{length} factors found "
            f"within scan limit {scan_limit}"
        )
    return factors


def reverse_residue(word: bytes) -> int:
    """Unique start residue mod 2^len(word), solved from the end backwards."""
    residue = 0
    modulus = 1
    for bit in reversed(word):
        modulus <<= 1
        if bit == 0:
            residue = 2 * residue % modulus
        else:
            residue = (2 * residue - 1) * pow(3, -1, modulus) % modulus
    return residue


def verify_realization(start: int, word: bytes) -> None:
    x = start
    for i, bit in enumerate(word):
        if x % 2 != bit:
            raise AssertionError(f"reverse residue parity mismatch at {i}")
        x = (3 * x + 1) // 2 if bit else x // 2


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--max-factor-h", required=True, type=int)
    parser.add_argument("--scan-limit", required=True, type=int)
    parser.add_argument("--carry-length", required=True, type=int)
    parser.add_argument("--max-reverse-h", required=True, type=int)
    args = parser.parse_args()
    root = args.root.resolve()
    bind(root)

    factor_rungs = [row for row in RUNGS if row[0] <= args.max_factor_h]
    reverse_rungs = [row for row in RUNGS if row[0] <= args.max_reverse_h]
    max_lam = max(
        (h + hp - 2) + hpp + hp - 1
        for h, _q, hp, _qp, hpp in factor_rungs
    )
    max_reverse_n = max(h + hp - 2 for h, _q, hp, _qp, _hpp in reverse_rungs)
    horizon = max(
        args.scan_limit + max_lam + 1,
        max_reverse_n + 2,
        args.scan_limit + args.carry_length + 1,
    )
    word = canonical_word(horizon)

    # Complete-language occurrence audit: every possible intercept factor, not
    # six samples, must contain the shifted plateau factor.
    for h, q, hp, _qp, hpp in factor_rungs:
        n_len = h + hp - 2
        lam = n_len + hpp + hp - 1
        target = word[1 : 1 + n_len]
        factors = factor_language(word, lam, args.scan_limit)
        starts = [factor.find(target) for factor in factors]
        if min(starts) < 0:
            raise AssertionError(f"({h},{q}) a length-Lambda factor avoids plateau")
        if max(starts) + n_len > lam:
            raise AssertionError(f"({h},{q}) occurrence is not contained in Lambda")
        print(
            f"PASS ({h},{q}) complete length-{lam} language "
            f"({len(factors)} factors): plateau starts <= {max(starts)} "
            f"and ends <= Lambda"
        )

    # Exhaust every short factor and every affine carry.  If j is a one
    # position, its normalized contribution is
    # 3^(ones after j) 2^j / 2^t; L584 claims it is <= 1.
    carry_checks = 0
    for length in range(1, args.carry_length + 1):
        factors = factor_language(word, length, args.scan_limit)
        for factor in factors:
            ones = sum(factor)
            if 3**ones > 3 * (1 << length):
                raise AssertionError(f"multiplier bound failed on {factor!r}")
            affine_c = 0
            one_positions = [j for j, bit in enumerate(factor) if bit]
            for index, j in enumerate(one_positions):
                after = len(one_positions) - index - 1
                numerator = 3**after * (1 << j)
                if numerator > 1 << length:
                    raise AssertionError(
                        f"carry term >1 at length={length}, factor={factor!r}, j={j}"
                    )
                affine_c += numerator
                carry_checks += 1
            if affine_c > (length + 1) * (1 << length):
                raise AssertionError(f"affine carry bound failed on {factor!r}")
    print(
        f"PASS language-wide carry attack through length {args.carry_length}: "
        f"{carry_checks} individual terms <= 1 after normalization"
    )

    # Reverse construction attacks the actual positive-integer threshold.
    for h, q, hp, qp, _hpp in reverse_rungs:
        n_len = h + hp - 2
        shifted = word[1 : 1 + n_len]
        residue = reverse_residue(shifted)
        start = residue if residue else 1 << n_len
        verify_realization(start, shifted)
        m = qp * ((1 << (hp - 2)) - 2 * q)
        b_safe = (m - 1).bit_length() - 1
        if start <= 1 << b_safe:
            raise AssertionError(
                f"({h},{q}) reverse realizer {start} violates Theorem C B_safe"
            )
        print(
            f"PASS ({h},{q}) reverse parity residue: least positive realizer "
            f"has {start.bit_length()} bits > 2^B_safe (B_safe={b_safe})"
        )

    # Exact entering-value ceilings and the internal numerical contradiction in
    # the statement's "measured price" sentence.
    displayed = {
        (19, 12): (312, 83),
        (84, 53): (2672, 568),
        (1054, 665): (126792, 25780),
    }
    mismatch_rows = []
    for h, q, hp, qp, hpp in RUNGS:
        n_len = h + hp - 2
        lam = n_len + hpp + hp - 1
        m = qp * ((1 << (hp - 2)) - 2 * q)
        rhs = m - 1 - (lam + 1)
        entering = 0
        while 3 * (1 << (entering + 1)) <= rhs:
            entering += 1
        if (h, q) in displayed:
            stated_window, stated_baseline = displayed[(h, q)]
            if stated_baseline != n_len + 1:
                raise AssertionError("baseline-window transcription changed")
            if stated_window == lam:
                raise AssertionError("expected L584 Lambda/window witness vanished")
            if stated_window != lam + n_len:
                raise AssertionError("displayed window is neither Lambda nor Lambda+N")
            mismatch_rows.append((h, q, n_len, lam, stated_window, entering))
    if len(mismatch_rows) != 3:
        raise AssertionError("did not recover all three Lambda/window witnesses")
    for h, q, n_len, lam, stated_window, entering in mismatch_rows:
        print(
            f"PASS REFUTATION WITNESS ({h},{q}): N={n_len}, Lambda={lam}, "
            f"but statement reports window={stated_window}=Lambda+N; "
            f"M-form sufficient ceiling={entering}"
        )

    # Mutation/falsifier: at length N the complete language has N+1 factors,
    # only one of which is the target, so replacing Lambda by N breaks the
    # occurrence assertion.
    h, q, hp, _qp, _hpp = factor_rungs[0]
    n_len = h + hp - 2
    target = word[1 : 1 + n_len]
    n_factors = factor_language(word, n_len, args.scan_limit)
    avoiding_factors = sorted(factor for factor in n_factors if target not in factor)
    if not avoiding_factors:
        raise AssertionError("Lambda->N mutation sentinel did not fail")
    avoiding = avoiding_factors[0]
    print(
        f"PASS failing input named: replacing Lambda by N={n_len} admits "
        f"the avoiding factor {avoiding.hex()}"
    )
    print(
        "ALL PASS: complete-factor, carry, reverse-residue, and statement-"
        "arithmetic attacks; the Lambda/window numerical clause is refuted"
    )


if __name__ == "__main__":
    main()
