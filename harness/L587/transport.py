#!/usr/bin/env python3
"""Exact rational audit of L587's interior, wrap, and rotation transports."""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product


def two(exponent: int) -> Fraction:
    if exponent >= 0:
        return Fraction(2**exponent)
    return Fraction(1, 2 ** (-exponent))


def rho(word: tuple[int, ...]) -> Fraction:
    q = len(word)
    height = 0
    total = Fraction(0)
    for i, letter in enumerate(word):
        total += 3 ** (q - 1 - i) * two(height)
        height += letter
    return total


def prefix(word: tuple[int, ...]) -> tuple[int, ...]:
    out = [0]
    for letter in word:
        out.append(out[-1] + letter)
    return tuple(out)


def move(word: tuple[int, ...], seam: int, delta: int) -> tuple[int, ...]:
    """One-based seam; seam=q is wrap."""

    q = len(word)
    raw = 0 if seam == q else seam
    ans = list(word)
    ans[(raw - 1) % q] += delta
    ans[raw] -= delta
    return tuple(ans)


def rotate(word: tuple[int, ...], cut: int) -> tuple[int, ...]:
    return word[cut:] + word[:cut]


def rational_mod(value: Fraction, modulus: int) -> int:
    return (value.numerator * pow(value.denominator, -1, modulus)) % modulus


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        action="store_true",
        help="delete the 2^delta multiplier in the wrap identity",
    )
    args = parser.parse_args()

    interior_cases = wrap_cases = congruence_cases = rotation_cases = 0
    interior_fail = wrap_fail = congruence_fail = rotation_fail = 0

    for q in range(2, 6):
        for word in product((1, 2, 3), repeat=q):
            heights = prefix(word)
            total_height = heights[-1]
            conductor = abs(2**total_height - 3**q)
            if conductor <= 1:
                continue
            base_rho = rho(word)

            for seam in range(1, q + 1):
                for delta in (-3, -2, -1, 1, 2, 3):
                    moved = move(word, seam, delta)
                    moved_rho = rho(moved)
                    mu = abs(delta)
                    eps = 1 if delta > 0 else -1
                    v = heights[seam] - (mu if delta < 0 else 0)

                    if seam < q:
                        interior_cases += 1
                        predicted = (
                            base_rho
                            + 3 ** (q - 1 - seam)
                            * two(heights[seam])
                            * (two(delta) - 1)
                        )
                        interior_fail += int(moved_rho != predicted)
                    else:
                        wrap_cases += 1
                        multiplier = Fraction(1) if args.control else two(delta)
                        lhs = multiplier * moved_rho
                        rhs = base_rho + (two(delta) - 1) * 3 ** (q - 1)
                        wrap_fail += int(lhs != rhs)

                        # This is the dossier's Laurent perturbation F.  It is
                        # congruent to 2^delta rho(w'), not generally equal to
                        # rho(w') itself.
                        f_value = (
                            base_rho
                            + eps
                            * (2**mu - 1)
                            * two(v)
                            * Fraction(1, 3)
                        )
                        congruence_cases += 1
                        expected = multiplier * moved_rho
                        congruence_fail += int(
                            rational_mod(f_value, conductor)
                            != rational_mod(expected, conductor)
                        )

                    moved_heights = prefix(moved)
                    moved_conductor = two(moved_heights[-1]) - 3**q
                    for cut in range(q):
                        c_i = sum(
                            3 ** (cut - 1 - m) * two(moved_heights[m])
                            for m in range(cut)
                        )
                        lhs = two(moved_heights[cut]) * rho(rotate(moved, cut))
                        rhs = 3**cut * moved_rho + c_i * moved_conductor
                        rotation_cases += 1
                        rotation_fail += int(lhs != rhs)

    checks = [
        ("interior exact identity", interior_fail == 0),
        ("wrap exact identity", wrap_fail == 0),
        ("wrap modular perturbation", congruence_fail == 0),
        ("rotation exact identity", rotation_fail == 0),
    ]
    print(
        f"interior_cases={interior_cases} failures={interior_fail}\n"
        f"wrap_cases={wrap_cases} failures={wrap_fail}\n"
        f"wrap_congruence_cases={congruence_cases} failures={congruence_fail}\n"
        f"rotation_cases={rotation_cases} failures={rotation_fail}"
    )
    for name, passed in checks:
        print(f"{'PASS' if passed else 'FAIL'} {name}")
    verdict = all(passed for _, passed in checks)
    print(f"CONTROL={args.control}")
    print(f"VERDICT={'PASS' if verdict else 'FAIL'}")
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
