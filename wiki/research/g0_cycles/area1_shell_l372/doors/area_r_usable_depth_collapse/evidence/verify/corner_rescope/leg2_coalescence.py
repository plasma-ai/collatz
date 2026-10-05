#!/usr/bin/env python3
"""Independent exact check of the two M21 coalescence identities."""

from __future__ import annotations

import argparse


CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1]


def words() -> dict[int, list[int]]:
    out = {0: [1], 1: [2]}
    for j in range(2, len(CF)):
        out[j] = out[j - 1] * CF[j] + out[j - 2]
    return out


def rho(word: list[int]) -> int:
    ans = 0
    power_two = 1
    for e in word:
        ans = 3 * ans + power_two
        power_two <<= e
    return ans


def perturb(word: list[int], branch: str, r: int) -> list[int]:
    z = list(word)
    if branch == "P":
        z[r - 1] += 2
        z[r] -= 1
        z[r + 1] -= 1
    else:
        z[r - 1] -= 1
        z[r] -= 1
        z[r + 1] += 2
    return z


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--control-bad-exponent", action="store_true")
    args = parser.parse_args()
    standard = words()
    checked = full_word_checks = 0

    for j in range(3, 14):
        word = standard[j]
        q = len(word)
        heights = [0]
        for e in word:
            heights.append(heights[-1] + e)
        base_rho = rho(word) if j <= 8 else 0
        for r in range(1, q - 1):
            p_local = (word[r - 1] + 2, word[r] - 1, word[r + 1] - 1)
            if min(p_local) >= 1:
                # Keep the two carry changes separate.  After division by
                # 2^E_r 3^(q-r-2), their coefficients are 9 and 4.
                direct_coefficient = 3 * ((1 << 2) - 1) + (1 << word[r]) * ((1 << 1) - 1)
                claimed_coefficient = 26 if args.control_bad_exponent else 13
                if direct_coefficient != claimed_coefficient:
                    if args.control_bad_exponent:
                        print(
                            "CONTROL FLIPPED: shifted M+ exponent predicts coefficient "
                            f"{claimed_coefficient}, direct carries give {direct_coefficient}"
                        )
                        return 1
                    print("REAL LEG FAIL: M+ coefficient")
                    return 1
                if j <= 8:
                    expected = 13 * (1 << heights[r]) * 3 ** (q - r - 2)
                    assert rho(perturb(word, "P", r)) - base_rho == expected
                    full_word_checks += 1
                checked += 1

            n_local = (word[r - 1] - 1, word[r] - 1, word[r + 1] + 2)
            if min(n_local) >= 1:
                # Relative to 2^(E_r-1) 3^(q-r-2), the changes are -3
                # and -6, not an imported collapsed formula.
                first = (1 - 2) * 3
                second = 2 * ((1 << (word[r] - 2)) - (1 << word[r]))
                direct_coefficient = first + second
                if direct_coefficient != -9:
                    print("REAL LEG FAIL: M- coefficient")
                    return 1
                if j <= 8:
                    expected = -(1 << (heights[r] - 1)) * 3 ** (q - r)
                    assert rho(perturb(word, "N", r)) - base_rho == expected
                    full_word_checks += 1
                checked += 1

    if checked == 145_996 and full_word_checks == 362:
        print(
            "REAL LEG PASS: 145996 interior valid sites give coefficients "
            "13 and -9; 362 full-word identities checked through j=8"
        )
        return 0
    print(f"REAL LEG FAIL: checked={checked}, full_word_checks={full_word_checks}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
