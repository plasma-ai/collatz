#!/usr/bin/env python3
"""Independent word-cylinder audit of L581's elementary core.

The author lifts a starting integer one bit at a time while repeatedly
advancing the shortcut map.  This leg instead composes the whole affine word
map, solves one global congruence modulo 2^L, and enumerates words in Gray-code
order.  All claim decisions use int/Fraction arithmetic.
"""

from __future__ import annotations

import argparse
import subprocess
from fractions import Fraction
from pathlib import Path

PIN = "bfee10d38d829b5326df0e757213070aea9bde8d"
TARGETS = {
    "math/g2_divergence/div/L581_supercritical_count_escape/_index.md":
        "298c0515f66a5bfc34f00e0ce3a46c9d3a9af685",
    "math/g2_divergence/div/L581_supercritical_count_escape/_proof.md":
        "2ebb1777ceebb72ce424238405c348fbad453d33",
    "math/g2_divergence/div/L581_supercritical_count_escape/evidence/main.py":
        "1609b5e28ee412dd5791703c5b6728bc627bada1",
}


def bind(root: Path) -> None:
    for path, expected in TARGETS.items():
        got = subprocess.run(
            ["git", "rev-parse", f"{PIN}:{path}"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
        if got != expected:
            raise AssertionError(
                f"frozen input mismatch for {path}: got {got}, want {expected}"
            )
        print(f"PASS frozen input: {path} -> {got}")


def shortcut(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def global_realizer(word: list[int]) -> int:
    """Least positive representative of the word cylinder modulo 2^L."""
    constant = 0
    ones = 0
    for i, bit in enumerate(word):
        if bit:
            constant = 3 * constant + (1 << i)
            ones += 1
    modulus = 1 << len(word)
    residue = (-constant * pow(3**ones, -1, modulus)) % modulus
    return modulus if residue == 0 else residue


def multipliers(word: list[int]) -> list[Fraction]:
    out = [Fraction(1)]
    for bit in word:
        out.append(out[-1] * (Fraction(3, 2) if bit else Fraction(1, 2)))
    return out


def mass_count(word: list[int], aa: list[Fraction], n: int) -> tuple[Fraction, int]:
    mass = Fraction(0)
    count = 0
    for j in range(n):
        if word[j] and aa[j] < aa[n]:
            mass += aa[n] / (3 * aa[j])
            count += 1
    return mass, count


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--length", required=True, type=int)
    parser.add_argument("--max-words", required=True, type=int)
    parser.add_argument("--max-width", required=True, type=int)
    args = parser.parse_args()
    if not 1 <= args.length <= 18:
        raise SystemExit("--length must lie in [1,18]")
    total = 1 << args.length
    if args.max_words != total:
        raise SystemExit(
            f"this exhaustive leg requires --max-words={total} at length "
            f"{args.length}"
        )
    if not 0 <= args.max_width <= 5:
        raise SystemExit("--max-width must lie in [0,5]")

    root = args.root.resolve()
    bind(root)

    checked_endpoints = 0
    checked_crossings = 0
    checked_odd_tame = 0
    checked_case1a = 0
    strict_zero_witness: tuple[list[int], int, int, Fraction] | None = None
    no_increment_witness: tuple[list[int], int, int, Fraction, Fraction] | None = None

    # The epsilon inequality in case 1b is scale-free, but test a bounded
    # rational grid as an independent arithmetic guard.
    eps_checks = 0
    for numerator in range(1, 33):
        for denominator in range(1, 17):
            limit = Fraction(numerator, denominator)
            eps = limit / 10
            if not Fraction(3, 2) * (limit - eps) > limit + eps:
                raise AssertionError(
                    f"case-1b epsilon inequality failed at L={limit}"
                )
            eps_checks += 1

    for serial in range(total):
        gray = serial ^ (serial >> 1)
        word = [(gray >> i) & 1 for i in range(args.length)]
        x0 = global_realizer(word)
        x = x0
        realized: list[int] = []
        for i, expected in enumerate(word):
            got = x & 1
            if got != expected:
                raise AssertionError(
                    f"global cylinder solve failed: word={word}, i={i}, "
                    f"x0={x0}, got={got}"
                )
            realized.append(got)
            x = shortcut(x)
        if realized != word:
            raise AssertionError(f"realized word mismatch: {word} vs {realized}")

        aa = multipliers(word)
        mass_count_cache: list[tuple[Fraction, int]] = [(Fraction(0), 0)]
        for n in range(1, args.length + 1):
            mass, count = mass_count(word, aa, n)
            mass_count_cache.append((mass, count))
            checked_endpoints += 1
            if mass < Fraction(count, 3):
                raise AssertionError(
                    f"corrected S>=nu/3 failed: word={word}, n={n}, "
                    f"S={mass}, nu={count}"
                )
            if count > 0 and not mass > Fraction(count, 3):
                raise AssertionError(
                    f"strict positive-count bound failed: word={word}, n={n}, "
                    f"S={mass}, nu={count}"
                )
            if count == 0 and strict_zero_witness is None:
                strict_zero_witness = (word.copy(), x0, n, mass)

        for width in range(args.max_width + 1):
            lo = Fraction(1 << width)
            hi = Fraction(1 << (width + 1))

            # Lemma 1, exhaustive over all endpoint pairs.
            for n1 in range(args.length + 1):
                if aa[n1] <= hi:
                    continue
                for n2 in range(n1 + 1, args.length + 1):
                    if aa[n2] <= lo:
                        checked_crossings += 1
                        if not any(
                            lo < aa[t] <= hi for t in range(n1 + 1, n2 + 1)
                        ):
                            raise AssertionError(
                                "crossing failed at "
                                f"word={word}, W={width}, n1={n1}, n2={n2}"
                            )

            odd_tame = [
                j for j in range(args.length)
                if word[j] == 1 and aa[j] <= lo
            ]
            for i, j in enumerate(odd_tame):
                checked_odd_tame += 1
                if aa[j + 1] != Fraction(3, 2) * aa[j]:
                    raise AssertionError(
                        f"odd exit identity failed: word={word}, j={j}"
                    )
                if not aa[j + 1] < hi:
                    raise AssertionError(
                        f"case-1b W+1 endpoint failed: word={word}, W={width}, "
                        f"j={j}, A(j+1)={aa[j+1]}"
                    )
                if aa[j + 1] > lo and no_increment_witness is None:
                    no_increment_witness = (
                        word.copy(), width, j, aa[j], aa[j + 1]
                    )

                # Case 1a's endpoint count, checked without choosing c1/c2:
                # every earlier odd-tame height below A(j) must already be
                # counted by nu(j).
                dips = sum(1 for k in odd_tame[:i] if aa[k] < aa[j])
                _mass, count = mass_count_cache[j]
                if count < dips:
                    raise AssertionError(
                        f"case-1a endpoint count failed: word={word}, W={width}, "
                        f"j={j}, nu={count}, dips={dips}"
                    )
                checked_case1a += 1

    if strict_zero_witness is None:
        raise AssertionError("no nu=0 witness found for the unqualified strict bound")
    if no_increment_witness is None:
        raise AssertionError("no witness found showing W+1 cannot be erased")

    word, x0, n, mass = strict_zero_witness
    print(
        "REFUTATION WITNESS (proof line 23, unqualified strict inequality): "
        f"word={''.join(map(str, word))}, least x={x0}, N={n}, "
        f"nu=0 and S={mass}; hence S>nu/3 is false.  The corrected "
        "S>=nu/3 and the strict bound for nu>0 passed everywhere."
    )
    word, width, j, before, after = no_increment_witness
    print(
        "MUTATION FAIL (erase W+1 in case 1b): "
        f"word={''.join(map(str, word))}, W={width}, j={j}, "
        f"A(j)={before}<=2^W but A(j+1)={after}>2^W."
    )
    print(
        "ALL CORE CHECKS PASS: "
        f"{total} Gray-code words of length {args.length}, "
        f"{checked_endpoints} S/nu endpoints, {checked_crossings} crossings "
        f"for W=0..{args.max_width}, {checked_odd_tame} odd-tame exits, "
        f"{checked_case1a} case-1a endpoint counts, {eps_checks} epsilon checks."
    )


if __name__ == "__main__":
    main()

